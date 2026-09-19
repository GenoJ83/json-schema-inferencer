from src.rules.builtin_rules import non_empty_rule, max_length_rule

def test_builtin_rules():
    r1 = non_empty_rule()
    assert r1.evaluate("hello") is True
    assert r1.evaluate("") is False

    r2 = max_length_rule(5)
    assert r2.evaluate("12345") is True
    assert r2.evaluate("123456") is False
