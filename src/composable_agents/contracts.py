"""Small durable records that later chapters will version and serialize."""

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any, Mapping


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True, slots=True)
class EvidenceRef:
    evidence_id: str
    source_uri: str
    captured_at: str
    facts: Mapping[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True, slots=True)
class ActionProposal:
    action_id: str
    kind: str
    target: str
    arguments: Mapping[str, Any]
    evidence_ids: tuple[str, ...]
    risk: RiskLevel

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["risk"] = self.risk.value
        return data


@dataclass(frozen=True, slots=True)
class RunLimits:
    max_steps: int
    max_seconds: int
    max_cost_usd: float

    def __post_init__(self) -> None:
        if self.max_steps < 1 or self.max_seconds < 1 or self.max_cost_usd < 0:
            raise ValueError("run limits must be positive; max_cost_usd may be zero")


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    run_id: str
    status: str
    completed_action_ids: tuple[str, ...] = ()
    evidence_ids: tuple[str, ...] = ()
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
