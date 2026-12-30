// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

#include "mod/ModSystem.h"

#include "Log.h"
#include "script/LuaBinding.h"

#include "lua.hpp"
#include "json.hpp"

#include <algorithm>
#include <fstream>
#include <set>
#include <system_error>

namespace jasperengine {

    namespace {

        bool readModFile(const std::filesystem::path& path, std::vector<unsigned char>& out) {
            std::ifstream file(path, std::ios::binary | std::ios::ate);
            if (!file) return false;
            const std::streamoff length = file.tellg();
            if (length < 0) return false;
            out.resize(static_cast<size_t>(length));
            file.seekg(0);
            if (length > 0) file.read(reinterpret_cast<char*>(out.data()), length);
            return static_cast<bool>(file);
        }

        std::string modPathText(const std::filesystem::path& path) {
            const std::u8string text = path.generic_u8string();
            return std::string(text.begin(), text.end());
        }

        class ModFileRange final : public ResourcePack::ContentRange {
        public:
            ModFileRange(std::filesystem::path path, uint64_t length) : path(std::move(path)), length(length) {}
            uint64_t size() const override { return length; }
            bool readRange(uint64_t from, unsigned char* dst, size_t count) const override {
                if (from > length || count > length - from) return false;
                std::ifstream file(path, std::ios::binary);
                if (!file.seekg(static_cast<std::streamoff>(from))) return false;
                file.read(reinterpret_cast<char*>(dst), static_cast<std::streamsize>(count));
                return static_cast<bool>(file);
            }
        private:
            std::filesystem::path path;
            uint64_t length;
        };

        // immutable once mounted, so any thread may read it
        class ModLayer final : public ResourcePack::ContentLayer {
        public:
            std::map<std::string, std::filesystem::path, std::less<>> files;

            const std::filesystem::path* find(std::string_view key) const {
                auto it = files.find(key);
                return it == files.end() ? nullptr : &it->second;
            }

            Hit contains(std::string_view key) const override { return find(key) ? Hit::Served : Hit::Build; }

            Hit size(std::string_view key, uint64_t& out) const override {
                const std::filesystem::path* path = find(key);
                if (!path) return Hit::Build;
                std::error_code error;
                out = std::filesystem::file_size(*path, error);
                return error ? failed(*path) : Hit::Served;
            }

            Hit read(std::string_view key, std::vector<unsigned char>& out) const override {
                const std::filesystem::path* path = find(key);
                if (!path) return Hit::Build;
                return readModFile(*path, out) ? Hit::Served : failed(*path);
            }

            Hit readOwned(std::string_view key, std::unique_ptr<unsigned char[]>& out, unsigned int& outSize) const override {
                std::vector<unsigned char> data;
                const Hit hit = read(key, data);
                if (hit != Hit::Served) return hit;
                out = std::make_unique<unsigned char[]>(data.size());
                std::copy(data.begin(), data.end(), out.get());
                outSize = static_cast<unsigned int>(data.size());
                return Hit::Served;
            }

            // nothing is kept in memory to point into: callers read
            Hit view(std::string_view key, std::span<const uint8_t>&) const override {
                return find(key) ? Hit::Failed : Hit::Build;
            }

            Hit openRange(std::string_view key, std::shared_ptr<const ResourcePack::ContentRange>& out) const override {
                const std::filesystem::path* path = find(key);
                if (!path) return Hit::Build;
                std::error_code error;
                const uint64_t length = std::filesystem::file_size(*path, error);
                if (error) return failed(*path);
                out = std::make_shared<ModFileRange>(*path, length);
                return Hit::Served;
            }

            void list(const std::string& prefix, std::vector<ResourcePack::DirEntry>& out) const override {
                for (auto it = files.lower_bound(prefix); it != files.end() && it->first.compare(0, prefix.size(), prefix) == 0; ++it) {
                    const size_t slash = it->first.find('/', prefix.size());
                    ResourcePack::DirEntry entry;
                    entry.name = it->first.substr(prefix.size(), slash == std::string::npos ? std::string::npos : slash - prefix.size());
                    entry.folder = slash != std::string::npos;
                    out.push_back(std::move(entry));
                }
            }

            long readIndex(std::string_view, const std::function<void(const std::string&)>&) const override { return -1; }

        private:
            static Hit failed(const std::filesystem::path& path) {
                Log::error("Mods: %s cannot be read", modPathText(path).c_str());
                return Hit::Failed;
            }
        };

        struct ModState {
            std::vector<ModInfo> mods;
            // kept alive after an unmount: a read on another thread may still hold a layer
            std::vector<std::unique_ptr<ModLayer>> layers;
        };

        ModState& modState() {
            static ModState* state = new ModState();
            return *state;
        }

        bool readModInfo(const std::filesystem::path& folder, ModInfo& out) {
            std::vector<unsigned char> bytes;
            if (!readModFile(folder / "mod.json", bytes)) return false;
            const nlohmann::json json = nlohmann::json::parse(bytes.begin(), bytes.end(), nullptr, false);
            if (!json.is_object()) return false;
            const auto text = [&](const char* key) {
                const auto it = json.find(key);
                return it != json.end() && it->is_string() ? it->get<std::string>() : std::string();
            };
            out.folder = folder;
            const std::u8string id = folder.filename().u8string();
            out.id = std::string(id.begin(), id.end());
            out.name = text("name");
            if (out.name.empty()) out.name = out.id;
            out.version = text("version");
            out.description = text("description");
            if (const auto it = json.find("priority"); it != json.end() && it->is_number_integer()) out.priority = it->get<int>();
            if (const auto it = json.find("enabled"); it != json.end() && it->is_boolean()) out.enabled = it->get<bool>();
            if (const auto it = json.find("requires"); it != json.end() && it->is_array()) {
                for (const auto& id : *it)
                    if (id.is_string()) out.dependencies.push_back(id.get<std::string>());
            }
            return true;
        }

        // The enabled mods whose requirements are all met, each after the ones it requires,
        // otherwise in the order given
        std::vector<ModInfo> loadOrder(const std::vector<ModInfo>& mods) {
            std::vector<ModInfo> waiting;
            for (const ModInfo& mod : mods)
                if (mod.enabled) waiting.push_back(mod);
            std::vector<ModInfo> order;
            std::set<std::string> loaded;
            const auto ready = [&](const ModInfo& mod) {
                return std::all_of(mod.dependencies.begin(), mod.dependencies.end(),
                                   [&](const std::string& id) { return loaded.count(id) != 0; });
            };
            for (;;) {
                const auto next = std::find_if(waiting.begin(), waiting.end(), ready);
                if (next == waiting.end()) break;
                loaded.insert(next->id);
                order.push_back(std::move(*next));
                waiting.erase(next);
            }
            for (const ModInfo& mod : waiting)
                Log::warn("Mods: %s is not loaded: a mod it requires is missing, off or requires it back", mod.id.c_str());
            return order;
        }

        // Mods.get(id): the value that mod's mod.lua returned, nil when none
        int luaGetModApi(lua_State* L) {
            luaL_checkstring(L, 1);
            lua_settop(L, 1);
            lua_rawget(L, lua_upvalueindex(1));
            return 1;
        }

        void addModFiles(const ModInfo& mod, ModLayer& layer) {
            for (const char* root : {"lua", "assets"}) {
                std::error_code error;
                std::filesystem::recursive_directory_iterator it(mod.folder / root, error), end;
                for (; !error && it != end; it.increment(error)) {
                    // a link could point anywhere on the player's disk
                    if (it->is_symlink(error) || !it->is_regular_file(error)) continue;
                    layer.files[modPathText(it->path().lexically_relative(mod.folder))] = it->path();
                }
            }
        }

    }

    std::vector<ModInfo> ModSystem::scan(const std::vector<std::filesystem::path>& roots) {
        std::map<std::string, ModInfo> found;
        for (const std::filesystem::path& root : roots) {
            std::error_code error;
            std::filesystem::directory_iterator it(root, error), end;
            for (; !error && it != end; it.increment(error)) {
                if (!it->is_directory(error)) continue;
                ModInfo info;
                if (readModInfo(it->path(), info)) found[info.id] = std::move(info);
                else Log::warn("Mods: %s has no readable mod.json: skipped", modPathText(it->path()).c_str());
            }
        }
        std::vector<ModInfo> mods;
        for (auto& [id, info] : found) mods.push_back(std::move(info));
        std::stable_sort(mods.begin(), mods.end(), [](const ModInfo& a, const ModInfo& b) { return a.priority < b.priority; });
        return mods;
    }

    void ModSystem::mount(const std::vector<ModInfo>& mods) {
        ModState& state = modState();
        auto layer = std::make_unique<ModLayer>();
        state.mods = loadOrder(mods);
        // files follow `mods` (priority), not the load order: a later one replaces an earlier one
        for (const ModInfo& mod : mods) {
            const bool loaded = std::any_of(state.mods.begin(), state.mods.end(),
                                            [&](const ModInfo& other) { return other.id == mod.id; });
            if (!loaded) continue;
            addModFiles(mod, *layer);
            Log::print("Mods: %s %s", mod.name.c_str(), mod.version.c_str());
        }
        if (layer->files.empty()) {
            ResourcePack::setModLayer(nullptr);
            return;
        }
        ResourcePack::setModLayer(layer.get());
        state.layers.push_back(std::move(layer));
    }

    void ModSystem::unmount() {
        ResourcePack::setModLayer(nullptr);
        modState().mods.clear();
    }

    const std::vector<ModInfo>& ModSystem::mounted() {
        return modState().mods;
    }

    void ModSystem::runScripts() {
        lua_State* L = LuaBinding::getLuaState();
        if (!L) return;
        const std::vector<ModInfo>& mods = mounted();

        lua_createtable(L, static_cast<int>(mods.size()), 0);
        for (size_t i = 0; i < mods.size(); i++) {
            lua_createtable(L, 0, 4);
            lua_pushstring(L, mods[i].id.c_str());
            lua_setfield(L, -2, "id");
            lua_pushstring(L, mods[i].name.c_str());
            lua_setfield(L, -2, "name");
            lua_pushstring(L, mods[i].version.c_str());
            lua_setfield(L, -2, "version");
            lua_pushstring(L, mods[i].description.c_str());
            lua_setfield(L, -2, "description");
            lua_rawseti(L, -2, static_cast<lua_Integer>(i + 1));
        }
        lua_newtable(L);                     // the mods' APIs, by id
        lua_pushvalue(L, -1);
        lua_pushcclosure(L, luaGetModApi, 1);
        lua_setfield(L, -3, "get");
        const int apis = luaL_ref(L, LUA_REGISTRYINDEX);
        lua_setglobal(L, "Mods");

        for (const ModInfo& mod : mods) {
            std::vector<unsigned char> source;
            if (!readModFile(mod.folder / "mod.lua", source)) continue;
            const std::string chunk = "@mods/" + mod.id + "/mod.lua";
            // text only: a crafted binary chunk can corrupt the Lua VM
            if (luaL_loadbufferx(L, reinterpret_cast<const char*>(source.data()), source.size(), chunk.c_str(), "t") != LUA_OK) {
                Log::error("Mods: %s", lua_tostring(L, -1));
                lua_pop(L, 1);
                continue;
            }
            lua_newtable(L);                 // the mod's globals
            lua_newtable(L);                 // their metatable
            lua_pushglobaltable(L);
            lua_setfield(L, -2, "__index");
            lua_setmetatable(L, -2);
            lua_setupvalue(L, -2, 1);        // _ENV of the chunk
            if (lua_pcall(L, 0, 1, 0) != LUA_OK) {
                Log::error("Mods: %s", lua_tostring(L, -1));
                lua_pop(L, 1);
                continue;
            }
            lua_rawgeti(L, LUA_REGISTRYINDEX, apis);
            lua_insert(L, -2);
            lua_setfield(L, -2, mod.id.c_str());
            lua_pop(L, 1);
        }
        luaL_unref(L, LUA_REGISTRYINDEX, apis);   // Mods.get keeps the table
    }

}
