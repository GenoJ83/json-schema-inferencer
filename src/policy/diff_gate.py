from typing import Dict, List, Set
from src.policy.evaluator import PolicyFinding


class BaselineDiffGate:
    """Separates net-new policy findings from acknowledged baseline fingerprints."""

    def __init__(self, baseline_fingerprints: Set[str]) -> None:
        self.baseline = set(baseline_fingerprints)

    def compare(self, current_findings: List[PolicyFinding]) -> Dict[str, List[PolicyFinding]]:
        new_findings = [f for f in current_findings if f.fingerprint not in self.baseline]
        existing = [f for f in current_findings if f.fingerprint in self.baseline]
        return {"new": new_findings, "existing": existing}
