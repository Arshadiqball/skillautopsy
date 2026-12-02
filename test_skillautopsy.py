import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import skillautopsy


class SkillAutopsyTests(unittest.TestCase):
    def test_failure_disables_and_writes_autopsy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skillautopsy.install(root, "review", "Check the diff.")
            status = skillautopsy.run_skill(root, "review", False, "Missed a failing test.")
            self.assertEqual(status, "disabled")
            self.assertFalse((root / "skills" / "review.md").exists())
            self.assertIn("Missed", (root / "autopsy" / "review.md").read_text(encoding="utf-8"))

    def test_disabled_skill_cannot_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skillautopsy.install(root, "review", "Check the diff.")
            skillautopsy.run_skill(root, "review", False, "failed")
            with self.assertRaises(RuntimeError):
                skillautopsy.run_skill(root, "review", True, "")

    def test_repair_restores_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skillautopsy.install(root, "review", "Check the diff.")
            skillautopsy.run_skill(root, "review", False, "failed")
            skillautopsy.repair(root, "review", "Check the diff and the tests.")
            self.assertEqual(skillautopsy.run_skill(root, "review", True, ""), "ok")

    def test_failure_without_note_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skillautopsy.install(root, "review", "Check the diff.")
            with self.assertRaises(ValueError):
                skillautopsy.run_skill(root, "review", False, "  ")

    def test_repair_without_autopsy_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skillautopsy.install(root, "review", "Check the diff.")
            with self.assertRaises(FileNotFoundError):
                skillautopsy.repair(root, "review", "new")


if __name__ == "__main__":
    unittest.main()
