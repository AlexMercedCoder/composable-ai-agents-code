"""A deterministic but intentionally tangled first agent."""

from __future__ import annotations

import json


PROVIDER = "local-demo-model-v1"
SYSTEM_PROMPT = """Investigate the failed process and propose one action.
Use amount_due as the finance team's certified outstanding balance.
Refunds require human approval. Return the application's exact JSON shape.
"""

INCIDENTS = {
    "invoice-1042": {
        "customer": "Northwind Bikes",
        "status": "payment_captured_order_cancelled",
        "amount_due": 0.0,
        "amount_captured": 249.0,
        "currency": "USD",
    }
}


def investigate(process_id: str) -> dict[str, object]:
    incident = INCIDENTS[process_id]
    if incident["status"] != "payment_captured_order_cancelled":
        return {"provider": PROVIDER, "process_id": process_id, "action": None}

    return {
        "provider": PROVIDER,
        "process_id": process_id,
        "evidence": incident,
        "action": {
            "kind": "refund_payment",
            "target": process_id,
            "amount": incident["amount_captured"],
            "currency": incident["currency"],
            "approval_required": "Refunds require human approval" in SYSTEM_PROMPT,
        },
    }


def main() -> None:
    print(json.dumps(investigate("invoice-1042"), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
