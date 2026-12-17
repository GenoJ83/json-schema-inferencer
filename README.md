# JSON Schema Inferencer & Contract Validator

[![CI](https://github.com/GenoJ83/json-schema-inferencer/actions/workflows/ci.yml/badge.svg)](https://github.com/GenoJ83/json-schema-inferencer/actions)
[![Release](https://img.shields.io/badge/release-v1.1.0-brightgreen)](https://github.com/GenoJ83/json-schema-inferencer/releases/tag/v1.1.0)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%20|%203.11%20|%203.12-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A **zero-dependency streaming JSON / NDJSON to JSON Schema Draft 2020-12 inferencer** and **data-contract validator**. Automatically deduces recursive nested objects and arrays, optional vs. required fields, nullable union types (`["null", "string"]`), numeric `minimum`/`maximum` bounds, and semantic string formats (`uuid`, `date-time`, `email`, `uri`, `ipv4`).

---

## Table of Contents

- [Architecture & Inference Flow](#architecture--inference-flow)
- [Key Capabilities](#key-capabilities)
- [Installation](#installation)
- [CLI Reference & Quickstart](#cli-reference--quickstart)
- [Captured Draft 2020-12 Schema Output](#captured-draft-2020-12-schema-output)
- [Project Structure](#project-structure)
- [Testing & CI Quality Gates](#testing--ci-quality-gates)
- [Contributing & Security](#contributing--security)

---

## Architecture & Inference Flow

```mermaid
flowchart LR
    Input["JSON Object / JSON Array / NDJSON Stream"] --> Parser["JsonStreamParser (src/parsers/json_parser.py)"]
    Parser --> Infer["JsonSchemaInferencer.infer_stream()"]
    Infer --> Rules["Type Union Merger + Semantic Format Detector + Numeric Bounds"]
    Rules --> Schema["JSON Schema Draft 2020-12 / Draft-07"]
    Schema & Input --> Val["validate_record() CI Contract Gate"]
```

---

## Key Capabilities

- **Multi-Format Input**: Seamlessly reads single JSON objects, JSON arrays, or newline-delimited JSON (`.ndjson`) telemetry streams.
- **Recursive Schema Synthesis**: Infers nested object `properties`/`required` and array `items` schemas across all observed records.
- **Smart Type & Format Deduction**: Promotes mixed `integer` + `number` streams to `number`, tracks nullable unions (`["null", "string"]`), excludes optional/nullable keys from `required`, and detects `uuid`, `date-time`, `email`, `uri`, and `ipv4` string formats.
- **Built-In Contract Validation**: Validate new event batches against a committed `.schema.json` file (`--validate-against`) returning exit code `1` on contract drift.
- **Zero Runtime Dependencies**: Pure Python standard library.

---

## Installation

```bash
git clone https://github.com/GenoJ83/json-schema-inferencer.git
cd json-schema-inferencer

pip install -e ".[dev]"
```

---

## CLI Reference & Quickstart

```bash
# Infer JSON Schema Draft 2020-12 from NDJSON stream
python -m src.cli --input examples/sample_events.ndjson > events.schema.json

# Infer Draft-07 instead
python -m src.cli --input examples/sample_events.ndjson --draft 07

# Validate incoming events against an existing schema (exits 1 on violations)
python -m src.cli --input examples/sample_events.ndjson --validate-against events.schema.json --json
```

| Flag | Default | Description |
|---|---|---|
| `--input`, `-i` | *(optional)* | Path to JSON or NDJSON payload file |
| `--draft` | `2020-12` | Target JSON Schema draft (`2020-12` or `07`) |
| `--validate-against` | `None` | Optional schema file path to validate `--input` records against |
| `--json` | `False` | Emit JSON validation summary |

---

## Captured Draft 2020-12 Schema Output

Running `python -m src.cli --input examples/sample_events.ndjson` produces:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "event_id": { "type": "string", "format": "uuid" },
    "timestamp": { "type": "string", "format": "date-time" },
    "user_email": { "type": "string", "format": "email" },
    "latency_ms": { "type": "number", "minimum": 42, "maximum": 118.5 },
    "source_ip": { "type": "string", "format": "ipv4" },
    "meta": {
      "type": "object",
      "properties": {
        "region": { "type": "string" },
        "retries": { "type": "integer", "minimum": 0, "maximum": 2 }
      },
      "required": ["region", "retries"]
    },
    "coupon": { "type": ["null", "string"] }
  },
  "required": ["event_id", "timestamp", "user_email", "latency_ms", "source_ip", "meta"]
}
```

---

## Project Structure

```text
json-schema-inferencer/
├── .github/workflows/ci.yml              # Python 3.10–3.12 matrix (Ruff, Mypy, Pytest + Coverage)
├── examples/sample_events.ndjson         # Multi-record NDJSON stream fixture
├── src/
│   ├── cli.py                            # `schema-infer` CLI entrypoint
│   ├── parsers/json_parser.py            # JSON / Array / NDJSON stream parser
│   └── engine/inferencer.py              # Draft 2020-12 inferencer & record contract validator
├── tests/test_e2e_schema_infer_cli.py    # Format, union, nested object, validation & CLI tests
└── pyproject.toml
```

---

## Testing & CI Quality Gates

```bash
ruff check src/parsers/json_parser.py src/engine/inferencer.py src/cli.py tests/test_e2e_schema_infer_cli.py
mypy src/parsers/json_parser.py src/engine/inferencer.py src/cli.py
PYTHONPATH=. pytest --cov=src/parsers --cov=src/engine --cov-report=term-missing tests/
```

---

## Contributing & Security

- Contribution guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- Security policy: [SECURITY.md](SECURITY.md)
- License: [MIT License](LICENSE)
