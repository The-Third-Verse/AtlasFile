"""Writes safezones.lua, the server's PvP safe zones as a flat list of spheres.

Usage, from the repository root:
    python tools/make_safezones.py atlas.lua <items export>.yaml <export date YYYY-MM-DD> safezones.lua

The items export is the item hierarchy exported from the server (YAML); its PVPConfig holds the safe zones.
Run it again on a new export whenever the server's safe zones change.

Reads PVPConfig from the export, and the atlas for each body's id, centre and radius.
Server rule (planetsAreSafeZones): each body gets its planetProperties atmosphericRadius; a body without an
entry gets planetSafeZoneFallbackRadius when its radius is at least planetSafeZoneFallbackMinSize.
"""
import math
import re
import sys

CENTRE_TOLERANCE = 10  # metres: a safeZones sphere this close to a body's centre is that body's zone

atlas_path, yaml_path, export_date, dst = sys.argv[1:5]

yaml = open(yaml_path, encoding='utf-8').read()
pvp = re.search(r'^PVPConfig:\n(.*?)^---', yaml, re.S | re.M).group(1)
if not re.search(r'^  planetsAreSafeZones: true$', pvp, re.M):
    sys.exit('planetsAreSafeZones is not true: the planet rule below does not apply')
fallback_radius = float(re.search(r'planetSafeZoneFallbackRadius: ([\d.]+)', pvp).group(1))
fallback_min = float(re.search(r'planetSafeZoneFallbackMinSize: ([\d.]+)', pvp).group(1))
spheres = [tuple(float(v) for v in m) for m in re.findall(
    r'centerX: (-?[\d.]+)\s+centerY: (-?[\d.]+)\s+centerZ: (-?[\d.]+)\s+radius: ([\d.]+)', pvp)]
props = [(n.strip(), float(r)) for n, r in re.findall(r'planetName: (.+)\n\s+atmosphericRadius: ([\d.]+)', pvp)]

bodies, body_id = {}, None
for line in open(atlas_path, encoding='utf-8').read().splitlines():
    m = re.match(r'\s*id = (\d+),', line)
    if m:
        body_id = int(m.group(1)); bodies[body_id] = {'id': body_id}
    m = re.match(r'\s*name = \{\s*"([^"]*)"', line)
    if m and body_id is not None:
        bodies[body_id]['name'] = m.group(1)
    m = re.match(r'\s*radius = ([\d.]+),', line)
    if m and body_id is not None:
        bodies[body_id]['radius'] = float(m.group(1))
    m = re.match(r'\s*center = \{ (-?[\d.]+), (-?[\d.]+), (-?[\d.]+) \},', line)
    if m and body_id is not None:
        bodies[body_id]['center'] = tuple(float(v) for v in m.groups())
missing = [k for k, b in bodies.items() if set(b) != {'id', 'name', 'radius', 'center'}]
if missing:
    sys.exit('atlas bodies with name, radius or center not read: %s' % missing)
by_name = {b['name']: b for b in bodies.values()}


def num(v):
    return str(int(v)) if float(v).is_integer() else repr(v)


def entry(kind, name, body_id, center, radius):
    return '  { kind = "%s", name = "%s", bodyId = %d, center = { %s }, radius = %s },' % (
        kind, name, body_id, ', '.join(num(c) for c in center), num(radius))


zones, not_in_atlas, unattached = [], [], 0
for x, y, z, r in spheres:
    body = min(bodies.values(), key=lambda b: math.dist(b['center'], (x, y, z)))
    if math.dist(body['center'], (x, y, z)) <= CENTRE_TOLERANCE:
        zones.append(entry('zone', body['name'], body['id'], (x, y, z), r))
        continue
    unattached += 1
    if unattached > 1:
        sys.exit('more than one safe zone is not centred on a body: give them names by hand')
    zones.append(entry('zone', 'Central', 0, (x, y, z), r))  # 0: space, as in ::pos{0,0,x,y,z}
planets = []
for name, r in props:
    body = by_name.get(name)
    if body is None:
        not_in_atlas.append(name)
        continue
    planets.append(entry('planet', name, body['id'], body['center'], r))
listed = {n for n, _ in props}
for body in sorted(bodies.values(), key=lambda b: b['id']):
    if body['name'] not in listed and body['radius'] >= fallback_min:
        planets.append(entry('planet', body['name'], body['id'], body['center'], fallback_radius))

out = [
    '-- Safe zones of The Third Verse server, from its PvP settings (PVPConfig) exported on %s.' % export_date,
    '--',
    '-- Every safe zone is a sphere: a point inside any of them is in a safe zone, a point outside all of them',
    '-- is in the PvP zone.',
    '--   kind: "zone" for a safe zone sphere of its own, "planet" for the bubble every planet and moon gets',
    '--   name: the body the sphere is centred on ("Central" for the central safe zone)',
    '--   bodyId: that body\'s id in atlas.lua; 0 for the central safe zone (0 is space, as in ::pos{0,0,x,y,z})',
    '--   center: world coordinates in metres; radius: metres from the centre',
    '--',
    '-- Planet bubbles: %d km for every planet and moon, except bodies under %d km radius (the Thades asteroids).'
    % (fallback_radius / 1000, fallback_min / 1000),
]
if not_in_atlas:
    out += ['-- The server also gives a bubble to bodies that atlas.lua does not have, so their position is not',
            '-- known here: %s.' % ', '.join(not_in_atlas),
            '-- They are moons of planets with a 10000 km zone, and moons orbit within 2000 km of their planet.']
out += ['', 'return {'] + zones + planets + ['}', '']
open(dst, 'w', encoding='utf-8', newline='').write('\r\n'.join(out))
print('zones %d, planet bubbles %d, not in atlas %s' % (len(zones), len(planets), not_in_atlas))
