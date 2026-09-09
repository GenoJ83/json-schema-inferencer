import os

def read_file_safe(path: str) -> str:
    if not os.path.exists(path): return ""
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()
