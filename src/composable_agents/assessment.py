"""The book's six-property architecture assessment."""

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import Mapping


class AssessmentProperty(StrEnum):
    REPLACEABLE = "replaceable"
    INSPECTABLE = "inspectable"
    PORTABLE = "portable"
    BOUNDED = "bounded"
    GROUNDED = "grounded"
    AUDITABLE = "auditable"


@dataclass(frozen=True, slots=True)
class AssessmentResult:
    checks: Mapping[AssessmentProperty, bool]

    def __post_init__(self) -> None:
        object.__setattr__(self, "checks", MappingProxyType(dict(self.checks)))
        missing = set(AssessmentProperty) - set(self.checks)
        extra = set(self.checks) - set(AssessmentProperty)
        if missing or extra:
            raise ValueError(f"assessment must contain all six properties; missing={missing}, extra={extra}")

    @property
    def passed(self) -> bool:
        return all(self.checks.values())

    @property
    def failed_properties(self) -> tuple[AssessmentProperty, ...]:
        return tuple(prop for prop in AssessmentProperty if not self.checks[prop])

    def summary(self) -> str:
        if self.passed:
            return "passed all six composability checks"
        failed = ", ".join(prop.value for prop in self.failed_properties)
        return f"failed: {failed}"


def assess(checks: Mapping[AssessmentProperty | str, bool]) -> AssessmentResult:
    normalized = {AssessmentProperty(key): value for key, value in checks.items()}
    return AssessmentResult(normalized)
