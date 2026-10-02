from collections import OrderedDict
from typing import Any, Optional

class MemoryLruCache:
    def __init__(self, capacity: int = 50):
        self.capacity = capacity
        self._cache = OrderedDict()

    def get(self, key: str) -> Optional[Any]:
        if key not in self._cache: return None
        self._cache.move_to_end(key)
        return self._cache[key]

    def set(self, key: str, value: Any) -> None:
        if key in self._cache: self._cache.move_to_end(key)
        self._cache[key] = value
        if len(self._cache) > self.capacity:
            self._cache.popitem(last=False)
