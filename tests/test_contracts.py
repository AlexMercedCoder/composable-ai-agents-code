import unittest

from composable_agents import ActionProposal, RiskLevel, RunLimits


class ContractTests(unittest.TestCase):
    def test_action_serializes_enum_as_portable_string(self) -> None:
        action = ActionProposal(
            action_id="action-1",
            kind="refund_payment",
            target="invoice-1042",
            arguments={"amount": 249.0, "currency": "USD"},
            evidence_ids=("evidence-1",),
            risk=RiskLevel.HIGH,
        )

        self.assertEqual(action.to_dict()["risk"], "high")

    def test_invalid_limits_fail_before_execution(self) -> None:
        with self.assertRaisesRegex(ValueError, "run limits"):
            RunLimits(max_steps=0, max_seconds=30, max_cost_usd=0.0)


if __name__ == "__main__":
    unittest.main()
