import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import patch_manager

class PatchManagerTests(unittest.TestCase):
    def test_sla_definitions(self):
        self.assertEqual(patch_manager.SLA_DAYS["Critical"], 7)
        self.assertEqual(patch_manager.SLA_DAYS["Medium"], 30)

    def test_assessment_flags_overdue_missing_update(self):
        rows, summary = patch_manager.assess(today=date(2026, 12, 29))
        self.assertTrue(any(r["overdue"] == "true" for r in rows))
        self.assertGreater(summary["assessed"], 0)

    def test_all_rows_have_compliance_fields(self):
        rows, _ = patch_manager.assess(today=date(2026, 12, 29))
        for row in rows:
            self.assertIn(row["compliant"], {"true", "false"})
            self.assertIn(row["overdue"], {"true", "false"})

if __name__ == "__main__":
    unittest.main()
