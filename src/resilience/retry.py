import time
from typing import Callable, Any

class RetryExecutor:
    @staticmethod
    def execute_with_retry(fn: Callable[[], Any], max_attempts: int = 3) -> Any:
        last_err = None
        for attempt in range(max_attempts):
            try:
                return fn()
            except Exception as e:
                last_err = e
        raise last_err
