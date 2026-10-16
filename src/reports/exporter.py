import json
from typing import Dict, Any

class ReportExporter:
    @staticmethod
    def to_json(title: str, metrics: Dict[str, Any]) -> str:
        return json.dumps({"title": title, "metrics": metrics}, indent=2)

    @staticmethod
    def to_markdown_table(metrics: Dict[str, Any]) -> str:
        lines = ["| Metric | Value |", "|---|---|"]
        for k, v in metrics.items():
            lines.append(f"| {k} | {v} |")
        return "\n".join(lines)
