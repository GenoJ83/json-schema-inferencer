from collections import deque
from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class WorkflowStep:
    step_id: str
    dependencies: List[str] = field(default_factory=list)
    estimated_seconds: float = 1.0
    retries: int = 0


class WorkflowDAG:
    """Directed Acyclic Graph scheduler with Kahn topological sorting and parallel layer grouping."""

    def __init__(self) -> None:
        self._steps: Dict[str, WorkflowStep] = {}

    def add_step(self, step: WorkflowStep) -> None:
        if step.step_id in self._steps:
            raise ValueError(f"Duplicate step_id: {step.step_id}")
        self._steps[step.step_id] = step

    def get_step(self, step_id: str) -> WorkflowStep:
        return self._steps[step_id]

    def validate(self) -> None:
        for step in self._steps.values():
            for dep in step.dependencies:
                if dep not in self._steps:
                    raise ValueError(f"Step '{step.step_id}' depends on unknown step '{dep}'")

    def execution_layers(self) -> List[List[str]]:
        self.validate()
        in_degree: Dict[str, int] = {sid: 0 for sid in self._steps}
        dependents: Dict[str, Set[str]] = {sid: set() for sid in self._steps}
        for sid, step in self._steps.items():
            for dep in step.dependencies:
                dependents[dep].add(sid)
                in_degree[sid] += 1

        ready = sorted(sid for sid, deg in in_degree.items() if deg == 0)
        layers: List[List[str]] = []
        visited = 0

        while ready:
            current_layer = list(ready)
            layers.append(current_layer)
            visited += len(current_layer)
            next_ready: List[str] = []
            for sid in current_layer:
                for child in sorted(dependents[sid]):
                    in_degree[child] -= 1
                    if in_degree[child] == 0:
                        next_ready.append(child)
            ready = sorted(next_ready)

        if visited != len(self._steps):
            raise ValueError("Cycle detected in workflow DAG")
        return layers

    def topological_order(self) -> List[str]:
        return [sid for layer in self.execution_layers() for sid in layer]
