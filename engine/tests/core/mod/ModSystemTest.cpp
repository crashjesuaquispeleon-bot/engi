// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

// Player mods (mod/ModSystem.h): which folders count and in what order, their files served over
// the game's through ResourcePack, and nothing served once unmounted.

#include <gtest/gtest.h>

#include "io/ResourcePack.h"
#include "mod/ModSystem.h"
#include "player/PlayerConfig.h"
#include "script/LuaBinding.h"

#include "lua.hpp"

#include <chrono>
#include <filesystem>
#include <fstream>
#include <string>
#include <vector>

namespace ModSystemTest_cpp {

using namespace jasperengine;

namespace {

class ModSystemFixture : public ::testing::Test {
protected:
    std::filesystem::path root;

    void SetUp() override {
        const auto stamp = std::chrono::steady_clock::now().time_since_epoch().count();
        root = std::filesystem::temp_directory_path() / ("je-mods-" + std::to_string(stamp));
        std::filesystem::create_directories(root);
    }

    void TearDown() override {
        ModSystem::unmount();
        std::error_code error;
        std::filesystem::remove_all(root, error);
    }

    void write(const std::string& path, const std::string& text) {
        std::filesystem::create_directories((root / path).parent_path());
        std::ofstream(root / path, std::ios::binary) << text;
    }

    static std::string read(const std::string& path) {
        std::vector<unsigned char> bytes;
        if (!ResourcePack::read(path, bytes)) return "<none>";
        return std::string(bytes.begin(), bytes.end());
    }
};

}

TEST_F(ModSystemFixture, ScanOrdersByPriorityAndSkipsFoldersWithoutAModFile) {
    write("b/mod.json", R"({"name":"Second","priority":5})");
    write("a/mod.json", R"({"version":"1.0"})");
    write("broken/mod.json", "not json");
    write("empty/readme.txt", "x");

    const std::vector<ModInfo> mods = ModSystem::scan({root, root / "does-not-exist"});

    ASSERT_EQ(mods.size(), 2u);
    EXPECT_EQ(mods[0].id, "a");
    EXPECT_EQ(mods[0].name, "a") << "no name: the folder's";
    EXPECT_EQ(mods[0].version, "1.0");
    EXPECT_EQ(mods[1].name, "Second");
}

TEST_F(ModSystemFixture, AMountedModsFilesReplaceTheGamesAndTheHigherPriorityWins) {
    write("low/mod.json", R"({"priority":0})");
    write("low/lua/hello.lua", "low");
    write("low/assets/only-low.txt", "kept");
    write("high/mod.json", R"({"priority":1})");
    write("high/lua/hello.lua", "high");
    write("off/mod.json", R"({"priority":9,"enabled":false})");
    write("off/lua/hello.lua", "off");

    ModSystem::mount(ModSystem::scan({root}));

    EXPECT_EQ(read("lua://hello.lua"), "high");
    EXPECT_EQ(read("asset://only-low.txt"), "kept");
    EXPECT_TRUE(ResourcePack::contains("lua://hello.lua"));
    uint64_t size = 0;
    EXPECT_TRUE(ResourcePack::size("asset://only-low.txt", size));
    EXPECT_EQ(size, 4u);
    EXPECT_EQ(ModSystem::mounted().size(), 2u);

    ResourcePack::RangeReader reader;
    ASSERT_TRUE(reader.open("asset://only-low.txt"));
    unsigned char part[2] = {};
    ASSERT_TRUE(reader.readRange(1, part, 2));
    EXPECT_EQ(std::string(part, part + 2), "ep");
}

TEST_F(ModSystemFixture, AModCannotReplaceAFileOutsideLuaAndAssets) {
    write("m/mod.json", "{}");
    write("m/game.json", "{}");
    write("m/lua/x.lua", "x");

    ModSystem::mount(ModSystem::scan({root}));

    EXPECT_FALSE(ResourcePack::contains("content://game.json"));
}

TEST_F(ModSystemFixture, UnmountingServesNothing) {
    write("m/mod.json", "{}");
    write("m/lua/x.lua", "x");
    ModSystem::mount(ModSystem::scan({root}));
    ASSERT_EQ(read("lua://x.lua"), "x");

    ModSystem::unmount();

    EXPECT_FALSE(ResourcePack::contains("lua://x.lua"));
    EXPECT_TRUE(ModSystem::mounted().empty());
}

TEST_F(ModSystemFixture, ModScriptsRunInOrderWithGlobalsOfTheirOwnAndAnErrorStopsOnlyItsMod) {
    write("a/mod.json", "{}");
    write("a/mod.lua", "mine = 'a'; _G.order = 'a'; error('broken on purpose')");
    write("b/mod.json", R"({"priority":1})");
    write("b/mod.lua", "_G.order = _G.order .. 'b'; _G.loaded = #Mods; _G.seen = tostring(mine)");

    LuaBinding::recreateLuaState();
    ModSystem::mount(ModSystem::scan({root}));
    ModSystem::runScripts();

    lua_State* L = LuaBinding::getLuaState();
    const auto global = [L](const char* name) {
        lua_getglobal(L, name);
        const std::string value = lua_isnil(L, -1) ? "<nil>" : lua_tostring(L, -1);
        lua_pop(L, 1);
        return value;
    };
    EXPECT_EQ(global("order"), "ab");
    EXPECT_EQ(global("loaded"), "2");
    EXPECT_EQ(global("seen"), "nil") << "a's global stayed a's";
    EXPECT_EQ(global("mine"), "<nil>");
}

TEST(ModSupportSetting, IsOffUnlessGameJsonTurnsItOn) {
    player::PlayerConfig config;
    EXPECT_FALSE(config.toJson().contains("mods"));
    config.modSupport = true;
    player::PlayerConfig back;
    std::string error;
    ASSERT_TRUE(player::PlayerConfig::fromJson(config.toJson(), back, error)) << error;
    EXPECT_TRUE(back.modSupport);
}

}  // namespace ModSystemTest_cpp
