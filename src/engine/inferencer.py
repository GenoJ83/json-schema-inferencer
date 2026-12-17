"""Recursive multi-record JSON Schema inferencer with format detection, union types, and schema validator."""
from __future__ import annotations

import re
from typing import Any, Dict, List

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
UUID_RE = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")
DATETIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")
URI_RE = re.compile(r"^https?://\S+$")
IPV4_RE = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}$")


def _detect_string_format(val: str) -> str | None:
    if UUID_RE.match(val):
        return "uuid"
    if DATETIME_RE.match(val):
        return "date-time"
    if EMAIL_RE.match(val):
        return "email"
    if URI_RE.match(val):
        return "uri"
    if IPV4_RE.match(val):
        return "ipv4"
    return None


def _json_type(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "boolean"
    if isinstance(val, int):
        return "integer"
    if isinstance(val, float):
        return "number"
    if isinstance(val, str):
        return "string"
    if isinstance(val, list):
        return "array"
    if isinstance(val, dict):
        return "object"
    return "string"


def _merge_types(types: set[str]) -> str | List[str]:
    if types == {"integer", "number"}:
        return "number"
    if "integer" in types and "number" in types:
        types = types - {"integer"}
    ordered = sorted(types)
    return ordered[0] if len(ordered) == 1 else ordered


class JsonSchemaInferencer:
    @staticmethod
    def infer_schema(data: Dict[str, Any]) -> Dict[str, Any]:
        """Backward-compatible single-record Draft-07 inferencer."""
        properties: Dict[str, Any] = {}
        required: List[str] = []
        for k, v in data.items():
            t = _json_type(v)
            prop: Dict[str, Any] = {"type": "string" if t == "null" else t}
            if t == "string":
                fmt = _detect_string_format(v)
                if fmt:
                    prop["format"] = fmt
            properties[k] = prop
            required.append(k)
        return {"$schema": "http://json-schema.org/draft-07/schema#", "type": "object", "properties": properties, "required": required}

    @classmethod
    def infer_stream(cls, records: List[Dict[str, Any]], draft: str = "2020-12") -> Dict[str, Any]:
        """Infers recursive JSON Schema across a stream of JSON/NDJSON records with required/nullable/format/bounds."""
        schema_uri = (
            "https://json-schema.org/draft/2020-12/schema"
            if draft == "2020-12"
            else "http://json-schema.org/draft-07/schema#"
        )
        if not records:
            return {"$schema": schema_uri, "type": "object", "properties": {}, "required": []}

        all_keys: list[str] = []
        for r in records:
            for k in r:
                if k not in all_keys:
                    all_keys.append(k)

        properties: Dict[str, Any] = {}
        required: List[str] = []
        n = len(records)

        for k in all_keys:
            present_vals = [r[k] for r in records if k in r]
            if len(present_vals) == n and all(v is not None for v in present_vals):
                required.append(k)
            types = {_json_type(v) for v in present_vals}
            merged_type = _merge_types(types)
            prop: Dict[str, Any] = {"type": merged_type}

            non_null = [v for v in present_vals if v is not None]
            if non_null and all(isinstance(v, str) for v in non_null):
                fmts = {_detect_string_format(v) for v in non_null}
                if len(fmts) == 1 and next(iter(fmts)) is not None:
                    prop["format"] = next(iter(fmts))
            elif non_null and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in non_null):
                prop["minimum"] = min(non_null)
                prop["maximum"] = max(non_null)
            elif non_null and all(isinstance(v, dict) for v in non_null):
                sub = cls.infer_stream(non_null, draft=draft)
                prop["properties"] = sub["properties"]
                prop["required"] = sub["required"]
            elif non_null and all(isinstance(v, list) for v in non_null):
                flat = [item for lst in non_null for item in lst]
                if flat:
                    if all(isinstance(item, dict) for item in flat):
                        sub = cls.infer_stream(flat, draft=draft)
                        prop["items"] = {"type": "object", "properties": sub["properties"], "required": sub["required"]}
                    else:
                        prop["items"] = {"type": _merge_types({_json_type(item) for item in flat})}
            properties[k] = prop

        return {"$schema": schema_uri, "type": "object", "properties": properties, "required": required}

    @classmethod
    def validate_record(cls, record: Dict[str, Any], schema: Dict[str, Any], prefix: str = "") -> List[str]:
        """Validates a record against an inferred JSON Schema (required fields, types, numeric bounds, nested objects)."""
        errors: List[str] = []
        for req in schema.get("required", []):
            if req not in record or record[req] is None:
                errors.append(f"{prefix}{req}: missing required field")
        props = schema.get("properties", {})
        for k, spec in props.items():
            if k not in record:
                continue
            val = record[k]
            actual_t = _json_type(val)
            allowed = spec.get("type")
            allowed_set = set(allowed) if isinstance(allowed, list) else {allowed}
            if "number" in allowed_set:
                allowed_set.add("integer")
            if actual_t not in allowed_set:
                errors.append(f"{prefix}{k}: expected {allowed}, got {actual_t}")
                continue
            if actual_t in ("integer", "number"):
                if "minimum" in spec and val < spec["minimum"]:
                    errors.append(f"{prefix}{k}: value {val} < minimum {spec['minimum']}")
                if "maximum" in spec and val > spec["maximum"]:
                    errors.append(f"{prefix}{k}: value {val} > maximum {spec['maximum']}")
            if actual_t == "object" and "properties" in spec:
                errors.extend(cls.validate_record(val, spec, prefix=f"{prefix}{k}."))
        return errors
