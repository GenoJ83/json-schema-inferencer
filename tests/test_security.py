from src.security.redactor import DataRedactor

def test_data_redactor():
    raw = "Connecting with api_key=secret123 and token=xyz"
    masked = DataRedactor.mask(raw)
    assert "secret123" not in masked
    assert "[REDACTED]" in masked
