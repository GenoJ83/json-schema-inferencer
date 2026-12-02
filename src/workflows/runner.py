from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional
from src.workflows.checkpoint import CheckpointStore
from src.workflows.dag import WorkflowDAG


@dataclass
class StepOutcome:
    step_id: str
    status: str
    attempts: int
    output: Any = None


class WorkflowRunner:
    """Executes DAG steps in topological order with retry support and checkpoint caching."""

    def __init__(self, dag: WorkflowDAG, checkpoint: Optional[CheckpointStore] = None) -> None:
        self.dag = dag
        self.checkpoint = checkpoint or CheckpointStore()

    def run(
        self,
        handlers: Dict[str, Callable[[Dict[str, Any]], Any]],
        initial_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, StepOutcome]:
        context: Dict[str, Any] = dict(initial_context or {})
        outcomes: Dict[str, StepOutcome] = {}

        for sid in self.dag.topological_order():
            step = self.dag.get_step(sid)
            dep_inputs = {d: outcomes[d].output for d in step.dependencies}
            cache_key = {"deps": dep_inputs, "ctx": context}
            cached = self.checkpoint.get_if_fresh(sid, cache_key)
            if cached is not None:
                outcomes[sid] = StepOutcome(sid, "SKIPPED_CACHED", attempts=0, output=cached)
                continue

            handler = handlers[sid]
            attempts = 0
            last_err: Optional[Exception] = None
            while attempts <= step.retries:
                attempts += 1
                try:
                    result = handler({"deps": dep_inputs, "ctx": context})
                    self.checkpoint.save(sid, cache_key, result)
                    outcomes[sid] = StepOutcome(sid, "SUCCEEDED", attempts=attempts, output=result)
                    last_err = None
                    break
                except Exception as exc:  # noqa: BLE001
                    last_err = exc
            if last_err is not None:
                raise RuntimeError(f"Step '{sid}' failed after {attempts} attempts: {last_err}") from last_err

        return outcomes
