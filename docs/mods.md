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
    "enabled": true
}
```

- A file replaces the game's file of the same path and name. Open the exported game's `lua/` and
  `assets/` folders to see what there is.
- Two mods replacing one file: the higher `priority` wins (ties: the later folder name).
- Only `lua/` and `assets/` are served. Symbolic links are skipped.
- Changes take effect the next time the game starts.

## mod.lua

Runs once, after the first scene has loaded, in load order. Each mod has its own globals (it reads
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

## Limits

- The editor's Play does not load mods: test with an exported game.
- There is no in-game screen to turn mods on and off; a mod is turned off with `"enabled": false`
  or by removing its folder.
- Android, iOS and web players have no practical way to add the folder; this is a desktop feature.
- There is no MCP tool for mods.
