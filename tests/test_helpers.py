from src.utils.helpers import read_file_safe

def test_read_file_safe():
    assert read_file_safe("/non/existent/path/999") == ""
