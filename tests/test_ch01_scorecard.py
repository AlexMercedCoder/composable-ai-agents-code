import unittest
from pathlib import Path

from examples.ch01_scorecard.run import PROFILES_DIR, load_profile, recommend_adoption


class Chapter1ScorecardTests(unittest.TestCase):
    def test_coupled_production_prototype_recommends_incremental_adoption(self) -> None:
        profile = load_profile(PROFILES_DIR / "coupled_invoice_prototype.json")
        report = recommend_adoption(profile)
        self.assertFalse(report["passed"])
        self.assertEqual(report["decision"], "adopt_incrementally")
        self.assertIn("governed evidence", report["recommended_first_step"])

    def test_short_lived_low_risk_tool_recommends_deliberate_coupling(self) -> None:
        profile = load_profile(PROFILES_DIR / "short_lived_triage.json")
        report = recommend_adoption(profile)
        self.assertFalse(report["passed"])
        self.assertEqual(report["decision"], "keep_deliberately_coupled")

    def test_missing_property_raises_value_error(self) -> None:
        bad_profile = {
            "name": "incomplete",
            "expected_lifetime_months": 12,
            "takes_consequential_actions": True,
            "shared_across_teams": False,
            "checks": {"replaceable": True},
        }
        with self.assertRaises(ValueError):
            recommend_adoption(bad_profile)


if __name__ == "__main__":
    unittest.main()
