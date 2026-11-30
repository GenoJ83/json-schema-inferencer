from typing import Callable, List, Dict, Any

class BatchWorkerPool:
    def __init__(self, concurrency: int = 4):
        self.concurrency = concurrency

    def run_all(self, fn: Callable[[Any], Any], items: List[Any]) -> List[Dict[str, Any]]:
        results = []
        for it in items:
            try:
                results.append({"status": "SUCCESS", "data": fn(it)})
            except Exception as e:
                results.append({"status": "ERROR", "error": str(e)})
        return results
