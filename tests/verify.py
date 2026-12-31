"""Check the published skill layout. See cases.md for behavioral checks."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "simpler"


class Package(unittest.TestCase):
    def test_skill_discovery(self):
        doc = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        start, metadata, instructions = doc.split("---", 2)
        self.assertEqual(start, "")
        fields = dict(line.split(": ", 1) for line in metadata.strip().splitlines())
        self.assertEqual(fields["name"], SKILL.name)
        self.assertTrue(0 < len(fields["description"]) <= 1024)
        self.assertTrue(instructions.strip())

    def test_invocation(self):
        interface = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$" + SKILL.name, interface)

    def test_document_links(self):
        for doc in [ROOT / "README.md", *SKILL.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((doc.parent / link).exists(), link)


if __name__ == "__main__":
    unittest.main()
