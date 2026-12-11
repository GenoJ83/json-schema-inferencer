from src.policy.evaluator import PolicyEngine, PolicyFinding, PolicyRule


def test_policy_engine_evaluation_and_gate():
    engine = PolicyEngine()
    engine.register(
        PolicyRule(
            rule_id="POL-001",
            description="Disallow root user",
            severity="ERROR",
            check_fn=lambda cfg: (
                [PolicyFinding("POL-001", "ERROR", "Root user enabled", "config.yml", 12)]
                if cfg.get("user") == "root"
                else []
            ),
        )
    )
    findings = engine.evaluate({"user": "root"})
    assert len(findings) == 1
    assert len(findings[0].fingerprint) == 16
    assert engine.should_fail(findings, fail_on="ERROR") is True
    assert engine.should_fail(findings, fail_on="CRITICAL") is False
