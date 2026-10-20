import re

class DataRedactor:
    TOKEN_REGEX = re.compile(r"(?i)(api_key|token|secret|password)\s*[:=]\s*[^\s,]+")

    @classmethod
    def mask(cls, text: str) -> str:
        return cls.TOKEN_REGEX.sub(r"\\1=[REDACTED]", text)
