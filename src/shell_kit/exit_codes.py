import json
from typing import Dict, Optional


class ExitCodeRegistry:
    """POSIX / sysexits-aligned semantic exit codes and machine-readable CLI error envelopes."""

    OK = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 64
    DATA_ERROR = 65
    POLICY_VIOLATION = 78
    TIMEOUT_ERROR = 124

    DESCRIPTIONS: Dict[int, str] = {
        OK: "Command completed successfully",
        GENERAL_ERROR: "Unhandled runtime error",
        USAGE_ERROR: "Invalid command-line usage or flags",
        DATA_ERROR: "Malformed input data or schema validation error",
        POLICY_VIOLATION: "Policy or guardrail threshold exceeded",
        TIMEOUT_ERROR: "Operation exceeded configured timeout",
    }

    @classmethod
    def error_envelope(cls, code: int, detail: str, hint: Optional[str] = None) -> str:
        payload = {
            "exit_code": code,
            "category": cls.DESCRIPTIONS.get(code, "Unknown error"),
            "detail": detail,
            "hint": hint or "",
        }
        return json.dumps(payload, indent=2, sort_keys=True)
