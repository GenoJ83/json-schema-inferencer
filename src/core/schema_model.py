from typing import Dict, Any

class InferredProperty:
    def __init__(self, name: str, prop_type: str, is_required: bool = True):
        self.name = name
        self.prop_type = prop_type
        self.is_required = is_required

    def to_schema_dict(self) -> Dict[str, Any]:
        return {"type": self.prop_type}
