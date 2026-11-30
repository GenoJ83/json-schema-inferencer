from typing import List, Callable, Any

class PipelineTransformer:
    def __init__(self):
        self._steps: List[Callable[[Any], Any]] = []

    def add_step(self, step_fn: Callable[[Any], Any]) -> None:
        self._steps.append(step_fn)

    def apply(self, data: Any) -> Any:
        res = data
        for s in self._steps:
            res = s(res)
        return res
