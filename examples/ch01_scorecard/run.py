"""Chapter 1 exercise: score an agent system and choose an adoption path."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from composable_agents.assessment import AssessmentProperty, assess

PROFILES_DIR = Path(__file__).resolve().parent / "profiles"

FIRST_SEAM_BY_PROPERTY: dict[AssessmentProperty, str] = {
    AssessmentProperty.GROUNDED: "Extract a governed evidence and semantic-definition boundary first (Chapter 4).",
    AssessmentProperty.BOUNDED: "Move authority, budget, and approval checks out of prompts into runtime software (Chapters 6 and 10).",
    AssessmentProperty.REPLACEABLE: "Introduce a versioned model or tool contract with a substitution test (Chapters 3 and 5).",
    AssessmentProperty.INSPECTABLE: "Emit structured run records for inputs, policies, tool calls, and outputs (Chapter 6).",
    AssessmentProperty.PORTABLE: "Externalize skills, profiles, and workflow definitions as reviewable artifacts (Chapters 7 to 9).",
    AssessmentProperty.AUDITABLE: "Separate durable audit records from short-lived debug logs (Chapter 11).",
}

PRIORITY_ORDER: tuple[AssessmentProperty, ...] = (
    AssessmentProperty.GROUNDED,
    AssessmentProperty.BOUNDED,
    AssessmentProperty.REPLACEABLE,
    AssessmentProperty.INSPECTABLE,
    AssessmentProperty.PORTABLE,
    AssessmentProperty.AUDITABLE,
)


def recommend_adoption(profile: dict[str, Any]) -> dict[str, Any]:
    result = assess(profile["checks"])
    lifetime = int(profile["expected_lifetime_months"])
    consequential = bool(profile["takes_consequential_actions"])
    shared = bool(profile["shared_across_teams"])

    if result.passed:
        decision = "maintain_with_recurring_drills"
        first_step = "Keep existing seams verified with recurring substitution and audit drills (Chapter 12)."
    elif lifetime <= 3 and not consequential and not shared:
        decision = "keep_deliberately_coupled"
        first_step = "Skip full platform seams for now; revisit if lifetime, risk, or team sharing grows."
    else:
        decision = "adopt_incrementally"
        first_failed = next(prop for prop in PRIORITY_ORDER if prop in result.failed_properties)
        first_step = FIRST_SEAM_BY_PROPERTY[first_failed]

    return {
        "system": profile["name"],
        "passed": result.passed,
        "summary": result.summary(),
        "failed_properties": [prop.value for prop in result.failed_properties],
        "decision": decision,
        "recommended_first_step": first_step,
    }


def load_profile(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate an agent architecture against the six composability properties."
    )
    parser.add_argument(
        "--profile",
        type=Path,
        help="Path to a JSON profile file. When omitted, evaluates both Chapter 1 sample profiles.",
    )
    args = parser.parse_args(argv)

    if args.profile is not None:
        report: Any = recommend_adoption(load_profile(args.profile))
    else:
        paths = [
            PROFILES_DIR / "coupled_invoice_prototype.json",
            PROFILES_DIR / "short_lived_triage.json",
        ]
        report = [recommend_adoption(load_profile(path)) for path in paths]

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
