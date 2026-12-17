"""End-to-end tests for NDJSON Draft 2020-12 inference, format/union/bounds detection, validation, and CLI."""
from __future__ import annotations

import json
import subprocess
import sys

from src.engine.inferencer import JsonSchemaInferencer
from src.parsers.json_parser import JsonStreamParser


def test_infers_formats_unions_nested_objects_and_validates_records():
    recs = JsonStreamParser.parse_file("examples/sample_events.ndjson")
    assert len(recs) == 3
    schema = JsonSchemaInferencer.infer_stream(recs, draft="2020-12")
    props = schema["properties"]
    assert props["event_id"]["format"] == "uuid"
    assert props["timestamp"]["format"] == "date-time"
    assert props["user_email"]["format"] == "email"
    assert props["source_ip"]["format"] == "ipv4"
    assert props["latency_ms"]["type"] == "number"
    assert props["latency_ms"]["minimum"] == 42
    assert props["coupon"]["type"] == ["null", "string"]
    assert "coupon" not in schema["required"]
    assert "event_id" in schema["required"]
    assert props["meta"]["properties"]["region"]["type"] == "string"

    for r in recs:
        assert JsonSchemaInferencer.validate_record(r, schema) == []
    bad = dict(recs[0], latency_ms=-10)
    assert JsonSchemaInferencer.validate_record(bad, schema)


def test_schema_infer_cli_infer_and_validate_roundtrip(tmp_path):
    p = subprocess.run(
        [sys.executable, "-m", "src.cli", "--input", "examples/sample_events.ndjson"],
        capture_output=True, text=True, check=True,
    )
    schema = json.loads(p.stdout)
    assert schema["$schema"].endswith("2020-12/schema")

    sfile = tmp_path / "inferred.schema.json"
    sfile.write_text(p.stdout, encoding="utf-8")
    pv = subprocess.run(
        [sys.executable, "-m", "src.cli", "--input", "examples/sample_events.ndjson", "--validate-against", str(sfile), "--json"],
        capture_output=True, text=True, check=True,
    )
    assert json.loads(pv.stdout)["valid"] is True
