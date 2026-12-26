"""Check the shared notes and attribution without opening a network connection."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Release(unittest.TestCase):
    def test_shared_notes_distinguish_sources_from_suggestions(self):
        for path in (ROOT/"library/decisions").glob("*.md"):
            sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]
            self.assertTrue(sections, path.name)
            for section in sections:
                with self.subTest(section=section.splitlines()[0]):
                    labels = re.findall(r"^\*\*([^*\n]+)\*\* ", section, re.M)
                    self.assertEqual(labels, ["Source summary", "Remix’s take", "Try"])
                    account, rest = section.split("**Remix’s take** ")
                    interpretation, experiment = rest.split("**Try** ")
                    self.assertRegex(account, r"\]\(https://[^)\s]+\)")
                    self.assertTrue(interpretation.strip() and experiment.strip())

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
