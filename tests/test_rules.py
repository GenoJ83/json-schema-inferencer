from src.rules.rule_base import ValidationRule

def test_validation_rule():
    r = ValidationRule("R001", "Must be positive", lambda x: x > 0)
    assert r.evaluate(5) is True
    assert r.evaluate(-1) is False
