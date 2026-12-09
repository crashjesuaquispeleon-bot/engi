// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

// The editor's display language (Preferences > General > Editor Language): English (the default,
// costs nothing) or Spanish. Text the editor draws is looked up whole in a table when the
// language is Spanish (ImGui::SetTextTranslateHook, libs/imgui/JASPER_PATCHES.md); a text with no
// entry stays in English. Widget IDs never change, so layouts and saved state are unaffected.

#pragma once

#include <string>

namespace jasperengine::editor {

class EditorLanguage {
public:
    // "en" or "es"
    static bool isLanguageCode(const std::string& code);
    // Applies the language: an unknown code reads as "en".
    static void set(const std::string& code);
    static const std::string& get();
    // The Spanish text of an English UI text, or nullptr. Exposed for the tests.
    static const char* spanishFor(const char* begin, const char* end);
};

} // namespace jasperengine::editor
