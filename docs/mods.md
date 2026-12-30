# Mods

A player drops folders into `mods/` and the game takes their files over its own and runs their
scripts. Off by default: turn on **Project Settings > Scripting > Mod Support** (`project.yaml`
`scripting.mod_support`), then export. A game without it does none of this.

**A mod is trusted code.** Its Lua has everything the game's Lua has, as with Minecraft: Java mods.
It is not a sandbox: tell players to install only mods they trust, and leave Mod Support off for a
game with accounts, purchases or ranked scores.

## Where mods go

| Folder | Notes |
| --- | --- |
| `mods/` next to the game's `assets/` folder | desktop exports |
| `mods/` in the game's user data folder | where the player can always write; wins over the one above for the same mod id |

## A mod

```
mods/
  my-mod/
    mod.json
    mod.lua          optional
    lua/             optional: replaces files under the game's lua/
    assets/          optional: replaces files under the game's assets/
```

`mod.json`, every key optional:

```json
{
    "name": "My mod",
    "version": "1.0",
    "description": "What it changes",
    "priority": 0,
    "requires": [],
    "enabled": true
}
```

- A file replaces the game's file of the same path and name. Open the exported game's `lua/` and
  `assets/` folders to see what there is.
- Two mods replacing one file: the higher `priority` wins (ties: the later folder name).
- Only `lua/` and `assets/` are served. Symbolic links are skipped.
- Changes take effect the next time the game starts.

## mod.lua

Runs once, before the first scene loads, in load order. Each mod has its own globals (it reads
the game's). The global `Mods` lists what is loaded: `id`, `name`, `version`, `description`.

```lua
local mod = {}

function mod:onUpdate()
    -- every frame
end

RegisterEngineEvent(mod, "onUpdate")

for _, info in ipairs(Mods) do
    print(info.name .. " " .. info.version)
end
```

An error is written to the log and the next mod still loads.

## Making new things

A mod can add files the game does not have and create objects with the game's Lua API. Put its
files under a folder of its own (`assets/mods/my-mod/`, `lua/mods/my-mod/`) so two mods do not
collide.

```lua
local enemy = {}

function enemy:onSceneLoaded()
    self.body = Model(Engine.scene)
    self.body:loadModel("mods/my-mod/enemy.glb")
    self.body:setPosition(0, 0, 0)

    self.music = AudioSource(Engine.scene)
    self.music:loadSound("mods/my-mod/theme.mp3")
    self.music:play()
end

RegisterEngineEvent(enemy, "onSceneLoaded")
```

A level of the mod's own (keep its `Scene` in a variable, or Lua frees it):

```lua
local level

SceneManager.registerScene(9001, "ModLevel", function()
    level = Scene()
    local floor = Primitive(level)
    floor:createBox(10, 1, 10)
    Engine.scene = level
end)
```

Go to it with `SceneManager.loadScene("ModLevel")` from a script or an event, not at the top of
`mod.lua`: the game's start scene loads after `mod.lua` runs. Use a scene id the game does not.

The game's own files and prefabs are reused by their path or name
(`GameObject.instantiate("Enemy")`). An export holds only what the game uses.

## A mod's own API

What `mod.lua` returns is the mod's API. Another mod, or the game's scripts, gets it with
`Mods.get("<folder name>")`; nil when that mod is not there.

```lua
-- mods/weather/mod.lua
local api = {}

function api.setRain(on)
    api.raining = on
end

return api
```

A mod that uses it lists it in its `mod.json`, `"requires": ["weather"]`, so it runs after it and
is left out (with a warning in the log) when it is missing:

```lua
Mods.get("weather").setRain(true)
```

The game's scripts run whether or not the player has the mod, so they check:

```lua
local weather = Mods and Mods.get("weather")
if weather then weather.setRain(true) end
```

`Mods` is nil in a game without Mod Support and in the editor's Play.

## Limits

- A mod is made of files and code; the editor has no mod-making screen, and a mod cannot add a
  scene or prefab saved by the editor.
- The editor's Play does not load mods: test with an exported game.
- There is no in-game screen to turn mods on and off; a mod is turned off with `"enabled": false`
  or by removing its folder.
- Android, iOS and web players have no practical way to add the folder; this is a desktop feature.
- There is no MCP tool for mods.
