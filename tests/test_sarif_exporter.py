import json
from src.policy.evaluator import PolicyFinding
from src.policy.sarif_exporter import SarifExporter


def test_sarif_v210_structure():
    findings = [
        PolicyFinding("SEC-101", "CRITICAL", "Hardcoded token detected", "app.env", 4),
        PolicyFinding("STY-002", "INFO", "Missing description field", "schema.json", 1),
    ]
    doc = json.loads(SarifExporter.to_json(findings, tool_name="audit-cli"))
    assert doc["version"] == "2.1.0"
    run = doc["runs"][0]
    assert run["tool"]["driver"]["name"] == "audit-cli"
    assert len(run["results"]) == 2
    assert run["results"][0]["level"] == "error"
    assert run["results"][1]["level"] == "note"
