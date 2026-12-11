# Chapter 1 Architecture Scorecard Worksheet

Use this worksheet before editing a JSON profile for `examples/ch01_scorecard/run.py`. The script summarizes booleans you supply; this worksheet records the concrete evidence behind each answer.

- **System name:**
- **Date assessed:**
- **Owner / team:**
- **Expected lifetime (months):**
- **Can propose or execute consequential actions?** (Yes / No; specify proposal-only vs. live side effects)
- **Shared across teams or runtimes?** (Yes / No)

## Six-property check

Mark **Pass** only if you can point to a concrete test, config file, or run record. If you are unsure, mark **Fail** and write the open question under **Unknowns**.

| Property | Question | Pass / Fail | Evidence (file, test, or run record) | Unknowns to check |
|---|---|---|---|---|
| Replaceable | Can you swap a model, tool server, or runtime without rewriting unrelated business logic? | | | |
| Inspectable | Can an engineer read inputs, policies, tool calls, and decisions from structured records? | | | |
| Portable | Can skills, profiles, workflows, or evaluations move to another compatible runtime? | | | |
| Bounded | Are authority, budgets, step caps, and approvals enforced in software outside the model? | | | |
| Grounded | Do claims and proposed actions trace to governed facts with provenance and shared definitions? | | | |
| Auditable | Can a reviewer reconstruct who requested work, what evidence and policy applied, what was approved, and what changed months later? | | | |

## Adoption decision

- **Immediate safety check:** If the system executes live side effects (payments, production writes, infrastructure changes) and **Bounded** failed, gate or disable those live actions first.
- **First seam to extract (or reason to stay coupled):**
- **Owner for the first seam:**
- **Acceptance test that proves the seam works:**
- **Reassessment trigger** (date, lifetime extension, new team consumer, or higher action risk):
