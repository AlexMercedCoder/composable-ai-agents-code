# Composable AI Agents

Companion code for *Composable AI Agents: Building open, portable, and governable agentic systems* by Alex Merced.

This repository turns the architecture described at [OpenAgenticPlatform.com](https://openagenticplatform.com/) into a cumulative, testable reference implementation. The book asks whether an agentic system is replaceable, inspectable, portable, bounded, grounded, and auditable. The code in this repository makes those properties observable through substitution, recovery, recombination, and audit exercises.

## Project status

Active development. Chapter 1 (`examples/ch01_scorecard/`) and the initial deterministic Chapter 2 fixture (`examples/ch02_baseline/`) are implemented and verified offline with Python 3.12's standard library. Later chapters listed in `docs/book-map.md` are planned and may move before their first tagged MEAP release.

## Chapter 1 quick links

- [Scorecard exercise README](examples/ch01_scorecard/README.md)
- [Six-question architecture worksheet](examples/ch01_scorecard/worksheet.md)
- [Sample profiles](examples/ch01_scorecard/profiles/)
- [Complete verified output capture](examples/ch01_scorecard/captures/expected_output.txt)
- [Chapter 1 primary reading list](resources/ch01-why-composable-agents-matter.md)

## What readers will build

The capstone is an operations and research agent that investigates a failed business process, gathers evidence from documents and governed tables, proposes a remediation, requests approval for consequential actions, and produces a traceable report.

The final repository will include:

- a transparent minimal agent harness;
- portable data, model, tool, identity, workflow, approval, and audit contracts;
- hosted and local model adapters;
- MCP-based tool connections and portable skills;
- deterministic evaluation fixtures and provider-swap tests;
- restart, duplicate-prevention, and exact-action approval exercises;
- a second change-risk application assembled from existing capabilities;
- LangGraph, Pi, and DeepSeek Harness comparison material where licensing permits.

## Quick start

Requirements: Python 3.12 or later. The initial scaffold uses only the standard library.

```bash
./verify.sh
```

A clean offline run prints `passed 4, failed 0`.

Run the Chapter 1 architecture scorecard:

```bash
PYTHONPATH=src python3 examples/ch01_scorecard/run.py
```

Run the intentionally coupled Chapter 2 baseline directly:

```bash
PYTHONPATH=src python3 examples/ch02_baseline/run.py
```

## Repository map

```text
docs/                    Architecture, book map, and implementation roadmap
examples/ch01_scorecard/ Chapter 1 six-property scorecard and adoption exercise
examples/ch02_baseline/  First working agent and its deliberate knots
resources/               Public research resources, specs, and chapter reading lists
src/composable_agents/   Shared contracts and assessment utilities
tests/                   Offline tests for contracts and invariants
verify.sh                One-command, no-network verification
```

See [docs/book-map.md](docs/book-map.md) for the chapter-by-chapter plan, [docs/architecture.md](docs/architecture.md) for the reference architecture, and [resources/README.md](resources/README.md) for research resources and primary specifications.

## Chapter snapshots

Each implementation chapter will receive two immutable tags:

- `chNN-start`: the state readers begin with;
- `chNN-complete`: the state after the chapter's exercise and checks pass.

The `main` branch will track the latest reviewed state. Releases will record the manuscript edition, Python version, dependency lock, provider versions, and known behavioral differences.

## Relationship to OpenAgenticPlatform

[OpenAgenticPlatform](https://github.com/AlexMercedCoder/OpenAgenticPlatform) explains and scores the vendor-neutral architecture. This repository is the book's laboratory. It contains the cumulative application, failures, migrations, fixtures, and evidence needed to test the architecture without turning the reference site into a book-specific codebase.

## Safety and cost

The default verification path uses deterministic local stand-ins and requires no API keys. Exercises that call paid models or external systems will be opt-in, clearly labeled, capped by documented budgets, and separated from offline tests. Never commit credentials or production data.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports that reproduce a contract violation, portability regression, or mismatch between the book and repository are especially useful.

## License

MIT License. See [LICENSE](LICENSE). The book's text is not part of this repository and is not covered by this license.
