from typing import Dict, Any, List
from src.core.schema_model import InferredProperty

class JsonSchemaInferencer:
    @staticmethod
    def infer_schema(data: Dict[str, Any]) -> Dict[str, Any]:
        properties = {}
        required = []
        for k, v in data.items():
            if isinstance(v, bool): t = "boolean"
            elif isinstance(v, int): t = "integer"
            elif isinstance(v, float): t = "number"
            elif isinstance(v, str): t = "string"
            elif isinstance(v, list): t = "array"
            elif isinstance(v, dict): t = "object"
            else: t = "string"
            properties[k] = {"type": t}
            required.append(k)
        return {"$schema": "http://json-schema.org/draft-07/schema#", "type": "object", "properties": properties, "required": required}
