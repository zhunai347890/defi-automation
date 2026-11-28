"""Unit tests for the DeFi research framework."""
import unittest

from src.defi_automation import Action, RiskLimits, Strategy


class TestStrategy(unittest.TestCase):
    def test_position_cap_enforced(self):
        s = Strategy("test", RiskLimits(max_position_pct=5.0), dry_run=True)
        result = s.evaluate(Action("big", "dex", "swap", 9.0))
        self.assertFalse(result["allowed"])
        self.assertTrue(result["dry_run"])

    def test_allowed_action(self):
        s = Strategy("test", RiskLimits(max_position_pct=5.0), dry_run=True)
        result = s.evaluate(Action("small", "dex", "swap", 1.0))
        self.assertTrue(result["allowed"])

    def test_report_is_json(self):
        s = Strategy("test", RiskLimits(), dry_run=True)
        s.evaluate(Action("small", "dex", "swap", 1.0))
        self.assertIn("prepared", s.report())


if __name__ == "__main__":
    unittest.main()
