"""Chapter 1 exercise: score an agent system and choose an adoption path.

This script summarizes reader-supplied boolean checks and applies a fixed
teaching heuristic. It does not inspect application code, validate controls,
or measure runtime portability.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from composable_agents.assessment import AssessmentProperty, assess

PROFILES_DIR = Path(__file__).resolve().parent / "profiles"

FIRST_SEAM_BY_PROPERTY: dict[AssessmentProperty, str] = {
    AssessmentProperty.GROUNDED: "Extract a governed evidence and semantic-definition boundary first.",
    AssessmentProperty.BOUNDED: "Move authority, budget, and approval checks out of prompts into runtime software.",
    AssessmentProperty.REPLACEABLE: "Introduce a versioned model or tool contract with a substitution test.",
    AssessmentProperty.INSPECTABLE: "Emit structured run records for inputs, policies, tool calls, and outputs.",
    AssessmentProperty.PORTABLE: "Externalize skills, profiles, and workflow definitions as reviewable artifacts.",
    AssessmentProperty.AUDITABLE: "Separate durable audit records from short-lived debug logs.",
}

PRIORITY_ORDER: tuple[AssessmentProperty, ...] = (
    AssessmentProperty.GROUNDED,
    AssessmentProperty.BOUNDED,
    AssessmentProperty.REPLACEABLE,
    AssessmentProperty.INSPECTABLE,
    AssessmentProperty.PORTABLE,
    AssessmentProperty.AUDITABLE,
)


def _require_bool(mapping: dict[str, Any], key: str, context: str) -> bool:
    if key not in mapping:
        raise ValueError(f"missing required boolean field '{key}' in {context}")
    value = mapping[key]
    if not isinstance(value, bool):
        raise ValueError(
            f"field '{key}' in {context} must be a JSON boolean (true or false), got {type(value).__name__}: {value!r}"
        )
    return value


def _require_nonneg_int(mapping: dict[str, Any], key: str) -> int:
    if key not in mapping:
        raise ValueError(f"missing required integer field '{key}'")
    value = mapping[key]
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(
            f"field '{key}' must be a nonnegative integer, got {type(value).__name__}: {value!r}"
        )
    return value


def validate_profile(profile: Any) -> dict[str, Any]:
    if not isinstance(profile, dict):
        raise ValueError("profile must be a JSON object")

    name = profile.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("field 'name' must be a non-empty string")

    lifetime = _require_nonneg_int(profile, "expected_lifetime_months")
    consequential = _require_bool(profile, "takes_consequential_actions", "profile")
    shared = _require_bool(profile, "shared_across_teams", "profile")

    live_actions = False
    if "executes_live_actions" in profile:
        live_actions = _require_bool(profile, "executes_live_actions", "profile")

    raw_checks = profile.get("checks")
    if not isinstance(raw_checks, dict):
        raise ValueError("field 'checks' must be a JSON object mapping all six properties to booleans")

    expected_keys = {prop.value for prop in AssessmentProperty}
    extra_keys = set(raw_checks) - expected_keys
    if extra_keys:
        raise ValueError(f"unknown property in checks: {sorted(extra_keys)}")

    validated_checks: dict[str, bool] = {}
    for prop in AssessmentProperty:
        validated_checks[prop.value] = _require_bool(raw_checks, prop.value, "checks")

    return {
        "name": name.strip(),
        "expected_lifetime_months": lifetime,
        "takes_consequential_actions": consequential,
        "executes_live_actions": live_actions,
        "shared_across_teams": shared,
        "checks": validated_checks,
    }


def recommend_adoption(profile: dict[str, Any]) -> dict[str, Any]:
    validated = validate_profile(profile)
    result = assess(validated["checks"])
    lifetime = validated["expected_lifetime_months"]
    consequential = validated["takes_consequential_actions"]
    live_actions = validated["executes_live_actions"]
    shared = validated["shared_across_teams"]

    if result.passed:
        decision = "maintain_with_recurring_drills"
        first_step = "Keep existing seams verified with recurring substitution and audit drills."
    elif lifetime <= 3 and not consequential and not shared:
        decision = "keep_deliberately_coupled"
        first_step = "Skip full platform seams for now; revisit if lifetime, risk, or team sharing grows."
    elif live_actions and AssessmentProperty.BOUNDED in result.failed_properties:
        decision = "constrain_live_actions_first"
        first_step = (
            "Disable or gate live side effects behind runtime authority checks first, "
            "then extract a governed evidence boundary."
        )
    else:
        decision = "adopt_incrementally"
        first_failed = next(prop for prop in PRIORITY_ORDER if prop in result.failed_properties)
        first_step = FIRST_SEAM_BY_PROPERTY[first_failed]

    return {
        "system": validated["name"],
        "passed": result.passed,
        "summary": result.summary(),
        "failed_properties": [prop.value for prop in result.failed_properties],
        "decision": decision,
        "recommended_first_step": first_step,
    }


def load_profile(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    return validate_profile(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Evaluate an agent architecture profile against the six composability properties."
    )
    parser.add_argument(
        "--profile",
        type=Path,
        help="Path to a JSON profile file. When omitted, evaluates both Chapter 1 sample profiles.",
    )
    args = parser.parse_args(argv)

    try:
        if args.profile is not None:
            report: Any = recommend_adoption(load_profile(args.profile))
        else:
            paths = [
                PROFILES_DIR / "coupled_invoice_prototype.json",
                PROFILES_DIR / "short_lived_triage.json",
            ]
            report = [recommend_adoption(load_profile(path)) for path in paths]
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
