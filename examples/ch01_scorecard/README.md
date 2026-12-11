# Chapter 1 exercise: architecture scorecard and adoption decision

This exercise applies the book's six-property assessment framework to an agent architecture profile and recommends whether to stay deliberately coupled, constrain live actions first, or adopt composability one seam at a time. It runs offline with the Python 3.12 standard library and requires no API keys.

The script summarizes JSON booleans you supply and applies a fixed teaching heuristic. It does not inspect application code, validate controls, or measure runtime portability. Use [worksheet.md](worksheet.md) first to record concrete evidence for each answer.

## Files

| Path | Purpose |
|---|---|
| `run.py` | Validates and evaluates one or more JSON architecture profiles using `composable_agents.assessment.assess` |
| `worksheet.md` | Standalone six-question review worksheet with space for evidence, unknowns, and reassessment triggers |
| `profiles/coupled_invoice_prototype.json` | Unfactored, proposal-only invoice-investigation prototype (long-lived, shared, consequential domain) |
| `profiles/short_lived_triage.json` | Two-month internal triage script (read-only, single team) illustrating deliberate coupling |
| `captures/expected_output.txt` | Exact captured stdout verified by `./verify.sh` |

## How to run

Run both built-in profiles from the repository root:

```bash
PYTHONPATH=src python3 examples/ch01_scorecard/run.py
```

Copy a profile, edit it with real JSON booleans (`true` or `false`), and evaluate your own system:

```bash
cp examples/ch01_scorecard/profiles/coupled_invoice_prototype.json my-agent-profile.json
PYTHONPATH=src python3 examples/ch01_scorecard/run.py --profile my-agent-profile.json
```

If your live system executes side effects directly (rather than only proposing actions), add `"executes_live_actions": true` to the profile. When `executes_live_actions` is `true` and `bounded` is `false`, the script recommends constraining live side effects before extracting other seams.

## Expected output

See [captures/expected_output.txt](captures/expected_output.txt) for the complete verified output.
