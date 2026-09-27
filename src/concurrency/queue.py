import collections
from typing import Any

class PriorityTaskQueue:
    def __init__(self, maxsize: int = 100):
        self.maxsize = maxsize
        self._items = collections.deque()

    def enqueue(self, item: Any) -> bool:
        if len(self._items) >= self.maxsize: return False
        self._items.append(item)
        return True

    def dequeue(self) -> Any:
        return self._items.popleft() if self._items else None

    def size(self) -> int: return len(self._items)
