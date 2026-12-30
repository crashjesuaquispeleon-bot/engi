// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

// Player mods (mod/ModSystem.h): which folders count and in what order, their files served over
// the game's through ResourcePack, and nothing served once unmounted.

#include <gtest/gtest.h>

#include "io/ResourcePack.h"
#include "mod/ModSystem.h"
#include "player/PlayerConfig.h"
#include "script/LuaBinding.h"
#include "Engine.h"
#include "manager/SceneManager.h"
#include "texture/CookedTextures.h"
#include "GpuEnvironment.h"
#include "TestSystem.h"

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

// What a mod can make: content the game does not have (a picture, a 3D model, a sound, a Lua module, a
// whole set built in a scene of its own) beside the game's own files.
TEST_F(ModSystemFixture, AModMakesNewThingsAndReusesTheGames) {
    const std::filesystem::path fixtures = std::filesystem::path(__FILE__).parent_path().parent_path() / "fixtures";
    const std::filesystem::path png = fixtures.parent_path().parent_path().parent_path().parent_path() / "editor/resources/icons/linux";
    std::filesystem::path picture;
    for (const auto& entry : std::filesystem::recursive_directory_iterator(png))
        if (entry.path().extension() == ".png") { picture = entry.path(); break; }
    ASSERT_FALSE(picture.empty());
    const auto copy = [this](const std::filesystem::path& from, const std::string& to) {
        std::filesystem::create_directories((root / to).parent_path());
        std::filesystem::copy_file(from, root / to);
    };

    copy(picture, "game/hero.png");
    write("mods/m/mod.json", "{}");
    copy(picture, "mods/m/assets/mods/m/monster.png");
    copy(fixtures / "audio/sweep.mp3", "mods/m/assets/mods/m/song.mp3");
    write("mods/m/assets/mods/m/rock.obj", "v 0 0 0\nv 1 0 0\nv 0 1 0\nf 1 2 3\n");
    write("mods/m/lua/mods/m/enemies.lua", "return { boss = 'Gran Roca' }");
    write("mods/m/mod.lua", R"(
        local enemies = require("mods.m.enemies")
        local mod = {}
        function mod:onSceneLoaded()
            local level = Scene()
            local wall = Primitive(level)
            wall:createBox(4, 2, 1)
            Sprite(level):setTexture("mods/m/monster.png")
            local mine = TextureData():loadTextureFromFile("mods/m/monster.png")
            local games = TextureData():loadTextureFromFile("hero.png")
            local none = TextureData():loadTextureFromFile("mods/m/nothing.png")
            local rock = Model(level)
            local model = rock:loadModel("mods/m/rock.obj")
            local music = AudioSource(level)
            local song = music:loadSound("mods/m/song.mp3") ~= 0
            _G.result = string.format("%s %s %s %s %s %s", enemies.boss, tostring(mine), tostring(games),
                                      tostring(model), tostring(song), tostring(none))
        end
        RegisterEngineEvent(mod, "onSceneLoaded")
    )");

    ASSERT_TRUE(test::GpuEnvironment::ensure()) << test::GpuEnvironment::unavailableReason();
    test::TestSystem::get().setAssetPath((root / "game").string());
    LuaBinding::recreateLuaState();
    ModSystem::mount(ModSystem::scan({root / "mods"}));
    ModSystem::runScripts();
    Engine::onSceneLoaded.call();

    lua_State* L = LuaBinding::getLuaState();
    lua_getglobal(L, "result");
    const std::string result = lua_isnil(L, -1) ? "<nil>" : lua_tostring(L, -1);
    lua_pop(L, 1);
    EXPECT_EQ(result, "Gran Roca true true true true false");

    Engine::onSceneLoaded.clear();
    LuaBinding::recreateLuaState();
    test::TestSystem::get().setAssetPath("");
}

// An export keeps processed copies of its textures; a mod's picture must be read instead
TEST_F(ModSystemFixture, AModsPictureReplacesTheBuildsProcessedCopy) {
    CookedTextures::setProvider([](const std::string&, CookedTextureEntry&) { return true; }, "desktop");
    write("m/mod.json", "{}");
    write("m/assets/hero.png", "x");
    CookedTextureEntry entry;
    ASSERT_TRUE(CookedTextures::find("hero.png", entry));

    ModSystem::mount(ModSystem::scan({root}));

    EXPECT_FALSE(CookedTextures::find("hero.png", entry));
    EXPECT_TRUE(CookedTextures::find("other.png", entry)) << "only the replaced one";
    CookedTextures::setProvider(nullptr, "");
}

// A level of the mod's own: registered beside the game's scenes and loaded by name
TEST_F(ModSystemFixture, AModAddsALevelAndGoesToIt) {
    write("m/mod.json", "{}");
    write("m/mod.lua", R"(
        SceneManager.registerScene(9001, "ModLevel", function()
            local level = Scene()
            Primitive(level):createBox(10, 1, 10)
            Engine.scene = level
            _G.level = level
            _G.built = true
        end)
        SceneManager.loadScene("ModLevel")
    )");

    ASSERT_TRUE(test::GpuEnvironment::ensure()) << test::GpuEnvironment::unavailableReason();
    LuaBinding::recreateLuaState();
    ModSystem::mount(ModSystem::scan({root}));
    ModSystem::runScripts();
    test::GpuEnvironment::drawFrames(3);

    lua_State* L = LuaBinding::getLuaState();
    lua_getglobal(L, "built");
    EXPECT_TRUE(lua_toboolean(L, -1));
    lua_pop(L, 1);
    EXPECT_EQ(SceneManager::getCurrentSceneName(), "ModLevel");

    SceneManager::clearAll();
    LuaBinding::recreateLuaState();
}

TEST_F(ModSystemFixture, AModOffersAnApiThatTheModsRequiringItAndTheGameCanCall) {
    // "a" sorts before "z", so only the requirement can put z first
    write("a/mod.json", R"({"requires":["z"]})");
    write("a/mod.lua", "_G.fromA = Mods.get('z').greet('a')");
    write("z/mod.json", "{}");
    write("z/mod.lua", "return { greet = function(who) return 'hi ' .. who end }");

    LuaBinding::recreateLuaState();
    ModSystem::mount(ModSystem::scan({root}));
    ModSystem::runScripts();

    lua_State* L = LuaBinding::getLuaState();
    ASSERT_EQ(luaL_dostring(L, "return fromA, Mods.get('z').greet('game'), Mods.get('a'), Mods.get('none')"), LUA_OK)
        << lua_tostring(L, -1);
    EXPECT_STREQ(lua_tostring(L, -4), "hi a");
    EXPECT_STREQ(lua_tostring(L, -3), "hi game");
    EXPECT_TRUE(lua_isnil(L, -2)) << "a returned nothing";
    EXPECT_TRUE(lua_isnil(L, -1));
    lua_pop(L, 4);
    LuaBinding::recreateLuaState();
}

TEST_F(ModSystemFixture, AModWhoseRequirementsAreNotMetIsNotLoaded) {
    write("lonely/mod.json", R"({"requires":["absent"]})");
    write("lonely/lua/lonely.lua", "x");
    write("after/mod.json", R"({"requires":["lonely"]})");
    write("one/mod.json", R"({"requires":["two"]})");
    write("two/mod.json", R"({"requires":["one"]})");
    write("fine/mod.json", "{}");

    ModSystem::mount(ModSystem::scan({root}));

    ASSERT_EQ(ModSystem::mounted().size(), 1u);
    EXPECT_EQ(ModSystem::mounted()[0].id, "fine");
    EXPECT_FALSE(ResourcePack::contains("lua://lonely.lua"));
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
