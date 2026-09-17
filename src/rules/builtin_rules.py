from src.rules.rule_base import ValidationRule

def non_empty_rule() -> ValidationRule:
    return ValidationRule("R101", "Value must not be empty", lambda x: bool(x))

def max_length_rule(limit: int = 255) -> ValidationRule:
    return ValidationRule("R102", f"Length must not exceed {limit}", lambda x: len(str(x)) <= limit)
