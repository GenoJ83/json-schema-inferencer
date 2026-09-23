from typing import Dict, List, Callable

class ExtensionPluginRegistry:
    def __init__(self):
        self._hooks: Dict[str, List[Callable]] = {}

    def register(self, hook: str, fn: Callable) -> None:
        self._hooks.setdefault(hook, []).append(fn)

    def dispatch(self, hook: str, *args, **kwargs) -> List:
        return [fn(*args, **kwargs) for fn in self._hooks.get(hook, [])]
