class SchemaValidator:
    @staticmethod
    def is_valid_name(val: str) -> bool:
        return bool(val and isinstance(val, str) and len(val.strip()) > 0)
