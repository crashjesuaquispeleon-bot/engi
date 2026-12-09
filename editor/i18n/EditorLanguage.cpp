// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

#include "i18n/EditorLanguage.h"

#include "imgui_internal.h"

#include <cstring>
#include <string_view>
#include <unordered_map>

namespace jasperengine::editor {

namespace {

struct EditorLanguageEntry {
    const char* english;
    const char* spanish;
};

const EditorLanguageEntry kEditorLanguageSpanish[] = {
#include "i18n/EditorLanguageEs.inc"
};

std::string currentEditorLanguage = "en";

const std::unordered_map<std::string_view, const char*>& editorLanguageSpanishTable() {
    static const std::unordered_map<std::string_view, const char*> table = [] {
        std::unordered_map<std::string_view, const char*> built;
        for (const EditorLanguageEntry& entry : kEditorLanguageSpanish)
            built.emplace(entry.english, entry.spanish);
        return built;
    }();
    return table;
}

const char* editorLanguageHook(const char* begin, const char* end) {
    return EditorLanguage::spanishFor(begin, end);
}

} // namespace

bool EditorLanguage::isLanguageCode(const std::string& code) {
    return code == "en" || code == "es";
}

void EditorLanguage::set(const std::string& code) {
    currentEditorLanguage = code == "es" ? "es" : "en";
    ImGui::SetTextTranslateHook(currentEditorLanguage == "es" ? &editorLanguageHook : nullptr);
}

const std::string& EditorLanguage::get() {
    return currentEditorLanguage;
}

const char* EditorLanguage::spanishFor(const char* begin, const char* end) {
    if (begin == nullptr) return nullptr;
    const size_t length = end != nullptr ? static_cast<size_t>(end - begin) : std::strlen(begin);
    // a long text is a sentence of data, not a label; a short one is looked up whole
    if (length == 0 || length > 80) return nullptr;
    const auto& table = editorLanguageSpanishTable();
    auto it = table.find(std::string_view(begin, length));
    return it == table.end() ? nullptr : it->second;
}

} // namespace jasperengine::editor
