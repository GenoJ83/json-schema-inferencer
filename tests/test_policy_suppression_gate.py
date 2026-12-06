from src.policy.diff_gate import BaselineDiffGate
from src.policy.evaluator import PolicyFinding
from src.policy.suppression import SuppressionRegistry, SuppressionWaiver


def test_suppression_waiver_expiry_and_baseline_gate():
    f1 = PolicyFinding("R1", "WARNING", "Legacy issue", "a.py", 10)
    f2 = PolicyFinding("R2", "ERROR", "New regression", "b.py", 20)

    reg = SuppressionRegistry()
    reg.add_waiver(SuppressionWaiver(f1.fingerprint, "Scheduled Q1 cleanup", "2026-12-31"))

    active, suppressed = reg.filter_findings([f1, f2], today="2026-12-10")
    assert [f.rule_id for f in active] == ["R2"]
    assert [f.rule_id for f in suppressed] == ["R1"]

    # After expiry, f1 becomes active again
    active_later, _ = reg.filter_findings([f1, f2], today="2027-01-05")
    assert len(active_later) == 2

    gate = BaselineDiffGate({f1.fingerprint})
    diff = gate.compare([f1, f2])
    assert [f.rule_id for f in diff["new"]] == ["R2"]
    assert [f.rule_id for f in diff["existing"]] == ["R1"]
