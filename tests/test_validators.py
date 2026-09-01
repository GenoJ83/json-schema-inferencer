from src.validators.schema_validator import SchemaValidator

def test_schema_validator():
    assert SchemaValidator.is_valid_name("valid_identifier") is True
    assert SchemaValidator.is_valid_name("") is False
