import unittest
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_atlas import REQUIRED_SKILL_SECTIONS, heading_names, validate_catalog


class TestHealthVietnamClinicalToolsSkill(unittest.TestCase):
    def test_skill_follows_required_atlas_structure(self):
        root = Path(__file__).resolve().parents[1]
        skill_path = root / "skills" / "research" / "health-vietnam-clinical-tools" / "SKILL.md"
        self.assertTrue(skill_path.is_file())
        text = skill_path.read_text(encoding="utf-8")
        headings = heading_names(text)
        for section in REQUIRED_SKILL_SECTIONS:
            self.assertIn(section.casefold(), headings)
        self.assertEqual(validate_catalog(root), [])


if __name__ == "__main__":
    unittest.main()
