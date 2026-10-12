from typing import Dict

class MetricsCounter:
    def __init__(self):
        self._counts: Dict[str, int] = {}

    def inc(self, metric: str, amount: int = 1) -> None:
        self._counts[metric] = self._counts.get(metric, 0) + amount

    def get(self, metric: str) -> int:
        return self._counts.get(metric, 0)
