"""Check the shared notes and attribution without opening a network connection."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Release(unittest.TestCase):
    def test_shared_notes_follow_the_format(self):
        for path in (ROOT/"library/decisions").glob("*.md"):
            sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]
            self.assertTrue(sections, path.name)
            for section in sections:
                with self.subTest(section=section.splitlines()[0]):
                    labels = re.findall(r"^\*\*([^*\n]+)\*\* ", section, re.M)
                    self.assertEqual([x for x in labels if x != "Skip if:"],
                                     ["Use when:", "Do:", "Why:", "Example:", "Source:"])
                    if "Skip if:" in labels:
                        self.assertEqual(labels.index("Skip if:"), 3)
                    self.assertLess(len(re.search(r"^\*\*Use when:\*\* (.+)$", section, re.M)[1]), 160)
                    source = section.split("**Source:** ")[1]
                    self.assertRegex(source, r"\]\(https://[^)\s]+\)")

    def test_license_notices(self):
        notice = (ROOT/"NOTICE.md").read_text(encoding="utf-8")
        for path, phrase in (
            (ROOT/"LICENSE", "MIT License"),
            (ROOT/"LICENSES/CC-BY-4.0.txt", "Attribution 4.0 International"),
        ):
            self.assertIn(phrase, path.read_text(encoding="utf-8"))
            self.assertIn(str(path.relative_to(ROOT)), notice)


if __name__ == "__main__":
    unittest.main()
