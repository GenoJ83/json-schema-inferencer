import hashlib
import json
from typing import Any, Dict, Optional


class CheckpointStore:
    """Content-addressed SHA-256 checkpoint store for resumable workflow steps."""

    def __init__(self) -> None:
        self._records: Dict[str, Dict[str, Any]] = {}

    @staticmethod
    def fingerprint(payload: Any) -> str:
        encoded = json.dumps(payload, sort_keys=True, default=str).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def save(self, step_id: str, input_payload: Any, output: Any) -> str:
        digest = self.fingerprint(input_payload)
        self._records[step_id] = {"fingerprint": digest, "output": output}
        return digest

    def get_if_fresh(self, step_id: str, input_payload: Any) -> Optional[Any]:
        rec = self._records.get(step_id)
        if not rec:
            return None
        if rec["fingerprint"] == self.fingerprint(input_payload):
            return rec["output"]
        return None

    def export_json(self) -> str:
        return json.dumps(self._records, indent=2, sort_keys=True)

    @classmethod
    def from_json(cls, raw: str) -> "CheckpointStore":
        store = cls()
        store._records = json.loads(raw)
        return store
