from typing import Dict
from src.workflows.dag import WorkflowDAG


class ExecutionPlanner:
    """Produces dry-run execution plans and critical-path duration estimates for a WorkflowDAG."""

    def __init__(self, dag: WorkflowDAG) -> None:
        self.dag = dag

    def summary(self) -> Dict[str, object]:
        layers = self.dag.execution_layers()
        serial_seconds = sum(self.dag.get_step(sid).estimated_seconds for layer in layers for sid in layer)
        parallel_seconds = sum(
            max(self.dag.get_step(sid).estimated_seconds for sid in layer)
            for layer in layers
        )
        return {
            "total_steps": sum(len(layer) for layer in layers),
            "stage_count": len(layers),
            "layers": layers,
            "serial_estimate_s": round(serial_seconds, 2),
            "parallel_estimate_s": round(parallel_seconds, 2),
        }

    def render_ascii(self) -> str:
        layers = self.dag.execution_layers()
        lines = []
        for idx, layer in enumerate(layers, start=1):
            lines.append(f"Stage {idx}: " + " | ".join(layer))
        return "\n".join(lines)
