import unittest

from composable_agents import AssessmentProperty, assess


class AssessmentTests(unittest.TestCase):
    def test_reports_failed_properties_in_framework_order(self) -> None:
        result = assess(
            {
                "replaceable": False,
                "inspectable": True,
                "portable": False,
                "bounded": True,
                "grounded": True,
                "auditable": True,
            }
        )

        self.assertFalse(result.passed)
        self.assertEqual(
            result.failed_properties,
            (AssessmentProperty.REPLACEABLE, AssessmentProperty.PORTABLE),
        )
        self.assertEqual(result.summary(), "failed: replaceable, portable")

    def test_requires_all_six_properties(self) -> None:
        with self.assertRaisesRegex(ValueError, "all six properties"):
            assess({"replaceable": True})


if __name__ == "__main__":
    unittest.main()
