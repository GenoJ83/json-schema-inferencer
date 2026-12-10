import json
from src.shell_kit.diff_renderer import StructuredDiffRenderer
from src.shell_kit.exit_codes import ExitCodeRegistry


def test_structured_diff_renderer():
    before = {"db": {"host": "localhost", "port": 5432}, "debug": True}
    after = {"db": {"host": "prod.internal", "port": 5432}, "cache": "redis"}
    entries = StructuredDiffRenderer.diff(before, after)
    by_path = {e.path: e.change_type for e in entries}
    assert by_path == {"cache": "ADDED", "db.host": "MODIFIED", "debug": "REMOVED"}
    rendered = StructuredDiffRenderer.render_text(entries)
    assert "~ db.host:" in rendered
    assert "+ cache:" in rendered


def test_exit_code_envelope():
    env = json.loads(
        ExitCodeRegistry.error_envelope(
            ExitCodeRegistry.POLICY_VIOLATION,
            "2 ERROR findings exceeded threshold",
            hint="Run with --baseline to compare against legacy debt",
        )
    )
    assert env["exit_code"] == 78
    assert "Policy" in env["category"]
