import time
import uuid

class ExecutionSpan:
    def __init__(self, name: str):
        self.name = name
        self.span_id = uuid.uuid4().hex[:16]
        self.start_time = time.perf_counter()
        self.duration_ms = 0.0

    def finish(self) -> float:
        self.duration_ms = round((time.perf_counter() - self.start_time) * 1000.0, 3)
        return self.duration_ms
