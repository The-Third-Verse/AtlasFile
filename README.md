How to use Updated Atlas File

1. Download Atlas.Lua file to installationdir\game\data\lua\autoconf\custom
2. Open your Seat, Programming Board, or any other LUA controller
3. Add a new library -> onStart
4. Paste the following code into it:
```
 package.preload['atlas'] = (function()
     local atlas = require("autoconf/custom/atlas")
     return atlas
 end)
```

or more use this safe load method that will load the original atlas if custom atlas do not exists
```
local s, atlas = pcall(require, "autoconf/custom/atlas")
if not s then
    atlas = require("atlas")
end
```

Explanation: 
When Lua requires a file from a folder, it first checks if the file has already been loaded by the script. It does this by looking into ```package.preload['file_name']```, which is a table that can be modified. In this case, we are adding our custom atlas file to that table, allowing Lua to load your custom version instead of the default one provided by NQ.
 

Safe zones
==========

`safezones.lua` lists the server's PvP safe zones. Every safe zone is a sphere: a position inside any of them is in a safe zone, a position outside all of them is in the PvP zone.

Each entry has:
- `kind`: `"zone"` for a safe zone sphere of its own (the central safe zone, and the 10,000 km zones around some planets), `"planet"` for the 500 km bubble every planet and moon gets
- `name`: the body the sphere is centred on (`"Central"` for the central safe zone)
- `bodyId`: that body's id in `atlas.lua`; `0` for the central safe zone (0 is space, as in `::pos{0,0,x,y,z}`)
- `center`: world coordinates in metres
- `radius`: metres from the centre

For your own construct, `construct.isInPvPZone()` and `construct.getDistanceToSafeZone()` already give the answer. This file is for any other position: an asteroid, a waypoint, a route.

1. Download safezones.lua to installationdir\game\data\lua\autoconf\custom
2. Load it in your script, for example:
```lua
local loaded, safeZones = pcall(require, "autoconf/custom/safezones")

-- true when position (world coordinates { x, y, z }) is in a safe zone, false when it is in the PvP zone,
-- nil when safezones.lua is not installed
local function isInSafeZone(position)
    if not loaded then
        return nil
    end
    for _, zone in ipairs(safeZones) do
        local dx = position[1] - zone.center[1]
        local dy = position[2] - zone.center[2]
        local dz = position[3] - zone.center[3]
        if dx * dx + dy * dy + dz * dz < zone.radius * zone.radius then
            return true
        end
    end
    return false
end
```

Updating safezones.lua: the safe zones come from the server's settings (PVPConfig). When they change, export the item hierarchy from the server again and run, from the repository root:
```
python tools/make_safezones.py atlas.lua <items export>.yaml <export date YYYY-MM-DD> safezones.lua
```
