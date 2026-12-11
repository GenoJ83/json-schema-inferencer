import datetime
from dataclasses import dataclass
from typing import Dict, List, Tuple
from src.policy.evaluator import PolicyFinding


@dataclass
class SuppressionWaiver:
    fingerprint: str
    reason: str
    expires_on: str  # YYYY-MM-DD


class SuppressionRegistry:
    """Applies time-bounded finding waivers while flagging expired suppressions."""

    def __init__(self) -> None:
        self._waivers: Dict[str, SuppressionWaiver] = {}

    def add_waiver(self, waiver: SuppressionWaiver) -> None:
        if not waiver.reason.strip():
            raise ValueError("Waiver justification reason cannot be empty")
        datetime.date.fromisoformat(waiver.expires_on)
        self._waivers[waiver.fingerprint] = waiver

    def filter_findings(
        self,
        findings: List[PolicyFinding],
        today: str,
    ) -> Tuple[List[PolicyFinding], List[PolicyFinding]]:
        ref_date = datetime.date.fromisoformat(today)
        active: List[PolicyFinding] = []
        suppressed: List[PolicyFinding] = []
        for f in findings:
            waiver = self._waivers.get(f.fingerprint)
            if waiver and datetime.date.fromisoformat(waiver.expires_on) >= ref_date:
                suppressed.append(f)
            else:
                active.append(f)
        return active, suppressed
