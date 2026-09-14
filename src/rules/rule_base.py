from typing import Callable, Any

class ValidationRule:
    def __init__(self, code: str, description: str, check_fn: Callable[[Any], bool]):
        self.code = code
        self.description = description
        self.check_fn = check_fn

    def evaluate(self, target: Any) -> bool:
        return self.check_fn(target)
