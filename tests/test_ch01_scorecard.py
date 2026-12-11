import tempfile
import unittest
from pathlib import Path

from examples.ch01_scorecard.run import PROFILES_DIR, load_profile, main, recommend_adoption


class Chapter1ScorecardTests(unittest.TestCase):
    def test_coupled_production_prototype_recommends_incremental_adoption(self) -> None:
        profile = load_profile(PROFILES_DIR / "coupled_invoice_prototype.json")
        report = recommend_adoption(profile)
        self.assertFalse(report["passed"])
        self.assertEqual(report["decision"], "adopt_incrementally")
        self.assertIn("governed evidence", report["recommended_first_step"])

    def test_live_unbounded_system_prioritizes_constraining_live_actions(self) -> None:
        profile = load_profile(PROFILES_DIR / "coupled_invoice_prototype.json")
        profile["executes_live_actions"] = True
        report = recommend_adoption(profile)
        self.assertEqual(report["decision"], "constrain_live_actions_first")
        self.assertIn("Disable or gate live side effects", report["recommended_first_step"])

    def test_short_lived_low_risk_tool_recommends_deliberate_coupling(self) -> None:
        profile = load_profile(PROFILES_DIR / "short_lived_triage.json")
        report = recommend_adoption(profile)
        self.assertFalse(report["passed"])
        self.assertEqual(report["decision"], "keep_deliberately_coupled")

    def test_three_month_boundary_stays_coupled_and_four_months_adopts(self) -> None:
        base = load_profile(PROFILES_DIR / "short_lived_triage.json")
        base["expected_lifetime_months"] = 3
        self.assertEqual(recommend_adoption(base)["decision"], "keep_deliberately_coupled")
        base["expected_lifetime_months"] = 4
        self.assertEqual(recommend_adoption(base)["decision"], "adopt_incrementally")

    def test_all_pass_profile_recommends_recurring_drills(self) -> None:
        profile = {
            "name": "verified-agent",
            "expected_lifetime_months": 24,
            "takes_consequential_actions": True,
            "shared_across_teams": True,
            "checks": {
                "replaceable": True,
                "inspectable": True,
                "portable": True,
                "bounded": True,
                "grounded": True,
                "auditable": True,
            },
        }
        report = recommend_adoption(profile)
        self.assertTrue(report["passed"])
        self.assertEqual(report["decision"], "maintain_with_recurring_drills")

    def test_string_false_is_rejected_not_treated_as_truthy(self) -> None:
        bad_profile = {
            "name": "string-booleans",
            "expected_lifetime_months": 12,
            "takes_consequential_actions": False,
            "shared_across_teams": False,
            "checks": {
                "replaceable": "false",
                "inspectable": "false",
                "portable": "false",
                "bounded": "false",
                "grounded": "false",
                "auditable": "false",
            },
        }
        with self.assertRaises(ValueError):
            recommend_adoption(bad_profile)

    def test_negative_lifetime_and_missing_property_raise_value_error(self) -> None:
        bad_lifetime = load_profile(PROFILES_DIR / "short_lived_triage.json")
        bad_lifetime["expected_lifetime_months"] = -1
        with self.assertRaises(ValueError):
            recommend_adoption(bad_lifetime)

        missing_check = {
            "name": "incomplete",
            "expected_lifetime_months": 12,
            "takes_consequential_actions": True,
            "shared_across_teams": False,
            "checks": {"replaceable": True},
        }
        with self.assertRaises(ValueError):
            recommend_adoption(missing_check)

    def test_cli_returns_nonzero_on_invalid_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_file = Path(tmpdir) / "bad.json"
            bad_file.write_text("{not valid json", encoding="utf-8")
            self.assertEqual(main(["--profile", str(bad_file)]), 2)


if __name__ == "__main__":
    unittest.main()
