import json
from typing import Dict, List
from src.policy.evaluator import PolicyFinding


class SarifExporter:
    """Exports policy findings in GitHub Code Scanning compatible SARIF v2.1.0 format."""

    LEVEL_MAP: Dict[str, str] = {
        "INFO": "note",
        "WARNING": "warning",
        "ERROR": "error",
        "CRITICAL": "error",
    }

    @classmethod
    def to_sarif_dict(
        cls,
        findings: List[PolicyFinding],
        tool_name: str = "cli-policy-engine",
        tool_version: str = "2.0.0",
    ) -> Dict[str, object]:
        seen_rules: Dict[str, Dict[str, object]] = {}
        results = []
        for f in findings:
            if f.rule_id not in seen_rules:
                seen_rules[f.rule_id] = {
                    "id": f.rule_id,
                    "shortDescription": {"text": f.message},
                }
            results.append(
                {
                    "ruleId": f.rule_id,
                    "level": cls.LEVEL_MAP.get(f.severity, "warning"),
                    "message": {"text": f.message},
                    "partialFingerprints": {"primaryLocationLineHash": f.fingerprint},
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {"uri": f.location},
                                "region": {"startLine": max(1, f.line)},
                            }
                        }
                    ],
                }
            )
        return {
            "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
            "version": "2.1.0",
            "runs": [
                {
                    "tool": {
                        "driver": {
                            "name": tool_name,
                            "version": tool_version,
                            "rules": list(seen_rules.values()),
                        }
                    },
                    "results": results,
                }
            ],
        }

    @classmethod
    def to_json(cls, findings: List[PolicyFinding], tool_name: str = "cli-policy-engine") -> str:
        return json.dumps(cls.to_sarif_dict(findings, tool_name=tool_name), indent=2)
