from src.workflows.checkpoint import CheckpointStore
from src.workflows.dag import WorkflowDAG, WorkflowStep
from src.workflows.planner import ExecutionPlanner
from src.workflows.runner import WorkflowRunner


def test_workflow_runner_retries_and_resumes_from_checkpoint():
    dag = WorkflowDAG()
    dag.add_step(WorkflowStep("load", estimated_seconds=2.0))
    dag.add_step(WorkflowStep("transform", dependencies=["load"], estimated_seconds=3.0, retries=1))

    plan = ExecutionPlanner(dag).summary()
    assert plan["total_steps"] == 2
    assert "Stage 1: load" in ExecutionPlanner(dag).render_ascii()

    calls = {"transform": 0}

    def transform_fn(payload):
        calls["transform"] += 1
        if calls["transform"] == 1:
            raise ValueError("transient glitch")
        return payload["deps"]["load"] * 10

    store = CheckpointStore()
    runner = WorkflowRunner(dag, checkpoint=store)
    out1 = runner.run({"load": lambda p: 7, "transform": transform_fn})
    assert out1["transform"].output == 70
    assert out1["transform"].attempts == 2

    # Second run skips both via SHA-256 checkpoint
    out2 = runner.run({"load": lambda p: 7, "transform": transform_fn})
    assert out2["load"].status == "SKIPPED_CACHED"
    assert out2["transform"].status == "SKIPPED_CACHED"
