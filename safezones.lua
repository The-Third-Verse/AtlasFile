-- Safe zones of The Third Verse server, from its PvP settings (PVPConfig) exported on 2026-12-23.
--
-- Every safe zone is a sphere: a point inside any of them is in a safe zone, a point outside all of them
-- is in the PvP zone.
--   kind: "zone" for a safe zone sphere of its own, "planet" for the bubble every planet and moon gets
--   name: the body the sphere is centred on ("Central" for the central safe zone)
--   bodyId: that body's id in atlas.lua; 0 for the central safe zone (0 is space, as in ::pos{0,0,x,y,z})
--   center: world coordinates in metres; radius: metres from the centre
--
-- Planet bubbles: 500 km for every planet and moon, except bodies under 10 km radius (the Thades asteroids).
-- The server also gives a bubble to bodies that atlas.lua does not have, so their position is not
-- known here: Feli Moon 1, Lacobus Moon 1, Lacobus Moon 2, Lacobus Moon 3, Ion Moon 1, Ion Moon 2.
-- They are moons of planets with a 10000 km zone, and moons orbit within 2000 km of their planet.

return {
  { kind = "zone", name = "Central", bodyId = 0, center = { 13771471, 7435803, -128971 }, radius = 18000000 },
  { kind = "zone", name = "Feli", bodyId = 83, center = { -43534464, 22565536, -48934464 }, radius = 10000000 },
  { kind = "zone", name = "Jago", bodyId = 9, center = { -94134465, 12765536, -3634464 }, radius = 10000000 },
  { kind = "zone", name = "Lacobus", bodyId = 98, center = { 98865536, -13534464, -934464 }, radius = 10000000 },
  { kind = "zone", name = "Ion", bodyId = 88, center = { 2865536, -99034464, -934464 }, radius = 10000000 },
  { kind = "zone", name = "Symeon", bodyId = 93, center = { 14165536, -85634464, -934464 }, radius = 10000000 },
  { kind = "zone", name = "Talemai", bodyId = 4, center = { -13234464, 55765536, 465536 }, radius = 10000000 },
  { kind = "planet", name = "Madis", bodyId = 1, center = { 17465536, 22665536, -34464 }, radius = 500000 },
  { kind = "planet", name = "Madis Moon 1", bodyId = 10, center = { 17448118.86, 22966848.03, 143079.98 }, radius = 500000 },
  { kind = "planet", name = "Madis Moon 2", bodyId = 11, center = { 17194626, 22243633.88, -214962.81 }, radius = 500000 },
  { kind = "planet", name = "Madis Moon 3", bodyId = 12, center = { 17520617.44, 22184726.9, -309986.22 }, radius = 500000 },
  { kind = "planet", name = "Alioth", bodyId = 2, center = { -8, -8, -126303 }, radius = 500000 },
  { kind = "planet", name = "Alioth Moon 1", bodyId = 21, center = { 457932.99, -1509009.24, 115525 }, radius = 500000 },
  { kind = "planet", name = "Alioth Moon 4", bodyId = 22, center = { -1692694.85, 729681.81, -411465.62 }, radius = 500000 },
  { kind = "planet", name = "Sanctuary", bodyId = 26, center = { -1404834.53, 562655.32, -285074.95 }, radius = 500000 },
  { kind = "planet", name = "Thades", bodyId = 3, center = { 29165536, 10865536, 65536 }, radius = 500000 },
  { kind = "planet", name = "Thades Moon 1", bodyId = 30, center = { 29214403.49, 10907080.7, 433861.28 }, radius = 500000 },
  { kind = "planet", name = "Thades Moon 2", bodyId = 31, center = { 29404194.34, 10432766.6, 19553.82 }, radius = 500000 },
  { kind = "planet", name = "Talemai", bodyId = 4, center = { -13234464, 55765536, 465536 }, radius = 500000 },
  { kind = "planet", name = "Talemai Moon 1", bodyId = 42, center = { -13058408.39, 55781856.76, 740177.66 }, radius = 500000 },
  { kind = "planet", name = "Talemai Moon 2", bodyId = 40, center = { -13503090.34, 55594324.49, 769836.53 }, radius = 500000 },
  { kind = "planet", name = "Talemai Moon 3", bodyId = 41, center = { -12800514.62, 55700257.46, 325207.84 }, radius = 500000 },
  { kind = "planet", name = "Feli", bodyId = 83, center = { -43534464, 22565536, -48934464 }, radius = 500000 },
  { kind = "planet", name = "Sicari", bodyId = 6, center = { 52765536, 27165536, 52065536 }, radius = 500000 },
  { kind = "planet", name = "Sinnen", bodyId = 7, center = { 52718347.17, 26962117.31, 51830774.69 }, radius = 500000 },
  { kind = "planet", name = "Sinnen Moon 1", bodyId = 70, center = { 52416510.67, 26795577.16, 51893332.65 }, radius = 500000 },
  { kind = "planet", name = "Teoma", bodyId = 8, center = { 80865536, 54665536, -934464 }, radius = 500000 },
  { kind = "planet", name = "Jago", bodyId = 9, center = { -94134464, 12765536, -3634464 }, radius = 500000 },
  { kind = "planet", name = "Lacobus", bodyId = 98, center = { 98865536, -13534464, -934464 }, radius = 500000 },
  { kind = "planet", name = "Symeon", bodyId = 93, center = { 14165536, -85634464, -934464 }, radius = 500000 },
  { kind = "planet", name = "Ion", bodyId = 88, center = { 2865536, -99034464, -934464 }, radius = 500000 },
  { kind = "planet", name = "Haven", bodyId = 27, center = { -1205152.02, 1124841.79, -2638867.62 }, radius = 500000 },
}
