from src.reports.exporter import ReportExporter

def test_report_exporter():
    data = {"invocations": 10, "passed": 10}
    md = ReportExporter.to_markdown_table(data)
    assert "| invocations | 10 |" in md
    js = ReportExporter.to_json("run", data)
    assert "invocations" in js
