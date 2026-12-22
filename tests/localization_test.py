# SPDX-License-Identifier: BSD-2-Clause-Patent
"""Check that all languages have the same keys and every key the sources name, however they pass it."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
KEY = re.compile(r'[a-z]+(\.[A-Za-z][A-Za-z0-9]*)+')


def table(locale):
    text = (ROOT / f'resources/{locale}.lproj/Localizable.strings').read_text()
    entries = re.findall(r'^"([^"]+)"\s*=\s*"(.+)";$', text, re.MULTILINE)
    return entries, dict(entries)


class LocalizationTest(unittest.TestCase):
    def test_keys(self):
        locales = ('en', 'zh-Hans', 'zh-Hant')
        tables = {locale: table(locale) for locale in locales}
        for locale, (entries, translations) in tables.items():
            with self.subTest(locale=locale):
                self.assertEqual(len(entries), len(translations), 'duplicate localization key')
        en = tables['en'][1]
        for locale in locales[1:]:
            with self.subTest(locale=locale):
                other = tables[locale][1]
                self.assertEqual(en.keys(), other.keys())
                for key in en:
                    self.assertEqual(re.findall(r'%[a-z@]', en[key]), re.findall(r'%[a-z@]', other[key]), key)

        # Any string literal shaped like a key in one of the tables' namespaces names a key.
        namespaces = {key.split('.')[0] for key in en}
        literals = {literal for source in [*ROOT.glob('src/*.[mh]')]
                    for literal in re.findall(r'@"([^"\\]*)"', source.read_text())}
        named = {literal for literal in literals if KEY.fullmatch(literal) and literal.split('.')[0] in namespaces}
        self.assertTrue(named)
        self.assertEqual(named - en.keys(), set())


if __name__ == '__main__':
    unittest.main()
