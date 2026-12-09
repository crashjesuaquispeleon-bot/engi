// (c) Eduardo Doria and contributors
// SPDX-License-Identifier: MIT

// The editor's display language: the Spanish table is looked up whole, a text without an entry
// stays English, and an unknown code reads as English.

#include "i18n/EditorLanguage.h"

#include <gtest/gtest.h>

#include <cstring>
#include <string>

namespace EditorLanguageTest_cpp {

using namespace jasperengine::editor;

namespace {

const char* spanish(const std::string& english) {
    return EditorLanguage::spanishFor(english.c_str(), english.c_str() + english.size());
}

}

TEST(EditorLanguage, KnownTextsAreLookedUpWhole) {
    ASSERT_NE(spanish("Hierarchy"), nullptr);
    EXPECT_STREQ(spanish("Hierarchy"), "Jerarquía");
    EXPECT_STREQ(spanish("Save Project As..."), "Guardar proyecto como...");
    EXPECT_EQ(spanish("Hierarch"), nullptr) << "a part of a text is not a text";
    EXPECT_EQ(spanish("Hierarchy "), nullptr);
    EXPECT_EQ(spanish("Cube"), nullptr) << "a name the user typed has no entry";
    EXPECT_EQ(spanish(""), nullptr);
}

TEST(EditorLanguage, ANulEndReadsToTheTerminator) {
    EXPECT_STREQ(EditorLanguage::spanishFor("Inspector", nullptr), "Inspector");
    EXPECT_STREQ(EditorLanguage::spanishFor("Console", nullptr), "Consola");
    EXPECT_EQ(EditorLanguage::spanishFor(nullptr, nullptr), nullptr);
}

TEST(EditorLanguage, ALongTextIsNeverTranslated) {
    EXPECT_EQ(spanish(std::string(200, 'a')), nullptr);
}

TEST(EditorLanguage, CodesAndDefault) {
    EXPECT_TRUE(EditorLanguage::isLanguageCode("en"));
    EXPECT_TRUE(EditorLanguage::isLanguageCode("es"));
    EXPECT_FALSE(EditorLanguage::isLanguageCode("fr"));
    EXPECT_FALSE(EditorLanguage::isLanguageCode(""));

    EditorLanguage::set("es");
    EXPECT_EQ(EditorLanguage::get(), "es");
    EditorLanguage::set("fr");
    EXPECT_EQ(EditorLanguage::get(), "en") << "an unknown code reads as English";
    EditorLanguage::set("en");
}

}  // namespace EditorLanguageTest_cpp
