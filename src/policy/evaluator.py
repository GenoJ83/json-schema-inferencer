import hashlib
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List


SEVERITY_RANK: Dict[str, int] = {
    "INFO": 1,
    "WARNING": 2,
    "ERROR": 3,
    "CRITICAL": 4,
}


@dataclass
class PolicyFinding:
    rule_id: str
    severity: str
    message: str
    location: str = "<input>"
    line: int = 1
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def fingerprint(self) -> str:
        raw = f"{self.rule_id}|{self.location}|{self.line}|{self.message}".encode("utf-8")
        return hashlib.sha256(raw).hexdigest()[:16]


@dataclass
class PolicyRule:
    rule_id: str
    description: str
    severity: str
    check_fn: Callable[[Any], List[PolicyFinding]]


class PolicyEngine:
    """Evaluates registered policy rules against target artifacts and checks severity gates."""

    def __init__(self) -> None:
        self._rules: Dict[str, PolicyRule] = {}

    def register(self, rule: PolicyRule) -> None:
        if rule.severity not in SEVERITY_RANK:
            raise ValueError(f"Unsupported severity: {rule.severity}")
        self._rules[rule.rule_id] = rule

    def evaluate(self, target: Any) -> List[PolicyFinding]:
        findings: List[PolicyFinding] = []
        for rule in self._rules.values():
            findings.extend(rule.check_fn(target))
        return findings

    @staticmethod
    def should_fail(findings: List[PolicyFinding], fail_on: str = "ERROR") -> bool:
        threshold = SEVERITY_RANK[fail_on]
        return any(SEVERITY_RANK.get(f.severity, 0) >= threshold for f in findings)
