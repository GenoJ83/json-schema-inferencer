# Contributing

Thanks for contributing!

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ruff check src/ tests/
pytest --cov=src --cov-report=term-missing tests/
```

Keep runtime dependencies at zero (Python standard library) and include CLI subprocess integration tests for every rule or output format.
