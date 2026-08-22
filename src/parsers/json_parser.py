import json
from typing import Dict, Any

class JsonStreamParser:
    @staticmethod
    def parse_payload(raw_json: str) -> Dict[str, Any]:
        return json.loads(raw_json)
