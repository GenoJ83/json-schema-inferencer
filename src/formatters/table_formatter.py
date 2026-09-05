class AsciiTableFormatter:
    @staticmethod
    def format_row(cols: list) -> str:
        return " | ".join(str(c) for c in cols)
