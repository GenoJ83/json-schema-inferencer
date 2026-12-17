"""CLI entrypoint (`schema-infer`) for streaming JSON/NDJSON schema inference and record validation."""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

from src import __version__
from src.engine.inferencer import JsonSchemaInferencer
from src.parsers.json_parser import JsonStreamParser


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="schema-infer", description="Streaming JSON/NDJSON to JSON Schema 2020-12 inferencer & validator")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--input", "-i", type=str, help="Path to JSON or NDJSON payload file")
    parser.add_argument("--draft", choices=["2020-12", "07"], default="2020-12", help="Target JSON Schema draft")
    parser.add_argument("--validate-against", type=str, default=None, help="Optional JSON Schema file to validate --input records against")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.input:
        print(f"[json-schema-inferencer] v{__version__} ready. Pass --input <events.ndjson> to infer schema.")
        return 0

    records = JsonStreamParser.parse_file(args.input)
    if args.validate_against:
        schema = json.loads(pathlib.Path(args.validate_against).read_text(encoding="utf-8"))
        all_errors: list[dict[str, Any]] = []
        for idx, rec in enumerate(records):
            errs = JsonSchemaInferencer.validate_record(rec, schema)
            if errs:
                all_errors.append({"record_index": idx, "errors": errs})
        if args.json:
            print(json.dumps({"valid": len(all_errors) == 0, "checked_records": len(records), "failures": all_errors}, indent=2))
        else:
            if not all_errors:
                print(f"Schema Validation PASSED ({len(records)} records).")
            else:
                for fail in all_errors:
                    print(f"  Record #{fail['record_index']}: {'; '.join(fail['errors'])}")
        return 1 if all_errors else 0

    schema = JsonSchemaInferencer.infer_stream(records, draft=args.draft)
    print(json.dumps(schema, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
