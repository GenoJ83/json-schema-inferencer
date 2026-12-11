import pytest
from src.workflows.dag import WorkflowDAG, WorkflowStep


def test_workflow_dag_layers():
    dag = WorkflowDAG()
    dag.add_step(WorkflowStep("fetch"))
    dag.add_step(WorkflowStep("lint", dependencies=["fetch"]))
    dag.add_step(WorkflowStep("audit", dependencies=["fetch"]))
    dag.add_step(WorkflowStep("report", dependencies=["lint", "audit"]))

    layers = dag.execution_layers()
    assert layers == [["fetch"], ["audit", "lint"], ["report"]]
    assert dag.topological_order() == ["fetch", "audit", "lint", "report"]


def test_workflow_dag_detects_cycles():
    dag = WorkflowDAG()
    dag.add_step(WorkflowStep("a", dependencies=["b"]))
    dag.add_step(WorkflowStep("b", dependencies=["a"]))
    with pytest.raises(ValueError, match="Cycle"):
        dag.execution_layers()
