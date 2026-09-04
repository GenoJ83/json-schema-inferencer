from src.cli import build_parser

def test_cli_parser():
    parser = build_parser()
    args = parser.parse_args(["--input", "sample.txt", "--json"])
    assert args.input == "sample.txt"
    assert args.json is True
