// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

// Player mods (docs/mods.md): folders a player drops into mods/ that replace files under lua/ and
// assets/ and run a mod.lua of their own. A game takes them only when its project turns Mod
// Support on; without it nothing here runs and no read pays for it.
//
// A mod is trusted code, as a Minecraft: Java mod is: its Lua has what the game's Lua has.

#pragma once

#include "Export.h"
#include "io/ResourcePack.h"

#include <filesystem>
#include <map>
#include <memory>
#include <string>
#include <vector>

namespace jasperengine {

    struct ModInfo {
        std::string id;          // the folder's name
        std::string name;        // mod.json "name", else the id
        std::string version;
        std::string description;
        int priority = 0;        // a higher priority wins a file both replace
        bool enabled = true;     // mod.json "enabled"
        std::vector<std::string> dependencies;  // mod.json "requires": ids loaded before this one
        std::filesystem::path folder;
    };

    class JASPERENGINE_API ModSystem {
    public:
        // The mods in `roots`, lowest priority first (ties: by id). A folder without a readable
        // mod.json is skipped with a warning; an id two roots hold is taken from the later root.
        static std::vector<ModInfo> scan(const std::vector<std::filesystem::path>& roots);

        // Serves the enabled mods' lua/ and assets/ files over the game's. Call before anything
        // reads content; replaces what was mounted before.
        static void mount(const std::vector<ModInfo>& mods);
        static void unmount();

        // What is mounted, in load order: a mod after the ones it requires. A mod that requires a
        // missing or disabled one, or is in a circle of requirements, is not mounted.
        static const std::vector<ModInfo>& mounted();

        // Runs each mounted mod's mod.lua, before the first scene loads, in load order, each with globals of its own (reads
        // fall through to the game's), and sets the Lua global Mods. What a mod.lua returns is that
        // mod's API, which Mods.get(id) gives to other mods and to the game. An error is logged and
        // the next mod still runs.
        static void runScripts();
    };

}
