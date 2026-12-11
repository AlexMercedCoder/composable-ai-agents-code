# Chapter 1 exercise: architecture scorecard and adoption decision

This exercise applies the book's six-property assessment framework to an agent architecture and recommends whether to stay deliberately coupled or adopt composability one seam at a time. It runs offline with the Python 3.12 standard library and requires no API keys.

## Files

| Path | Purpose |
|---|---|
| `run.py` | Evaluates one or more JSON architecture profiles using `composable_agents.assessment.assess` |
| `profiles/coupled_invoice_prototype.json` | Unfactored invoice-investigation prototype (long-lived, shared, takes consequential actions) |
| `profiles/short_lived_triage.json` | Two-month internal triage script (read-only, single team) illustrating deliberate coupling |
| `captures/expected_output.txt` | Exact captured stdout verified by `./verify.sh` |

## How to run

Run both built-in profiles from the repository root:

```bash
PYTHONPATH=src python3 examples/ch01_scorecard/run.py
```

Evaluate your own architecture profile:

```bash
PYTHONPATH=src python3 examples/ch01_scorecard/run.py \
  --profile examples/ch01_scorecard/profiles/coupled_invoice_prototype.json
```

## Expected output

```json
[
  {
    "decision": "adopt_incrementally",
    "failed_properties": [
      "replaceable",
      "inspectable",
      "portable",
      "bounded",
      "grounded",
      "auditable"
    ],
    "passed": false,
    "recommended_first_step": "Extract a governed evidence and semantic-definition boundary first (Chapter 4).",
    "summary": "failed: replaceable, inspectable, portable, bounded, grounded, auditable",
    "system": "coupled-invoice-prototype"
  },
  {
    "decision": "keep_deliberately_coupled",
    "failed_properties": [
      "replaceable",
      "portable",
      "grounded",
      "auditable"
    ],
    "passed": false,
    "recommended_first_step": "Skip full platform seams for now; revisit if lifetime, risk, or team sharing grows.",
    "summary": "failed: replaceable, portable, grounded, auditable",
    "system": "short-lived-hackathon-triage"
  }
]
```
