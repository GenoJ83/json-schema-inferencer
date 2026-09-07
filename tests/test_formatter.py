from src.formatters.table_formatter import AsciiTableFormatter

def test_ascii_formatter():
    assert AsciiTableFormatter.format_row(["A", "B"]) == "A | B"
