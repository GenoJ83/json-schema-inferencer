"""Streaming JSON object, JSON array, and NDJSON parser."""
from __future__ import annotations

import json
import pathlib
from typing import Any, Dict, List


class JsonStreamParser:
    @staticmethod
    def parse_payload(raw_json: str) -> Dict[str, Any]:
        return dict(json.loads(raw_json))

    @staticmethod
    def parse_records(raw_text: str) -> List[Dict[str, Any]]:
        stripped = raw_text.strip()
        if not stripped:
            return []
        if stripped.startswith("["):
            parsed = json.loads(stripped)
            return [dict(item) for item in parsed if isinstance(item, dict)]
        if stripped.startswith("{") and "\n" not in stripped:
            return [dict(json.loads(stripped))]
        # Try single pretty-printed JSON object first, then NDJSON
        try:
            obj = json.loads(stripped)
            if isinstance(obj, dict):
                return [obj]
        except json.JSONDecodeError:
            pass
        records: List[Dict[str, Any]] = []
        for line in stripped.splitlines():
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            if isinstance(item, dict):
                records.append(item)
        return records

    @classmethod
    def parse_file(cls, path: str | pathlib.Path) -> List[Dict[str, Any]]:
        return cls.parse_records(pathlib.Path(path).read_text(encoding="utf-8"))
