# Declarative Workflow DAG Engine

The `src/workflows/` package orchestrates multi-step CLI pipelines with topological ordering, dry-run planning, and SHA-256 step checkpointing.

## Components
- **`WorkflowDAG`**: Validates dependencies, detects cycles, and groups independent steps into parallel layers.
- **`CheckpointStore`**: Caches step outputs keyed by SHA-256 hashes of inputs to avoid redundant recomputation.
- **`ExecutionPlanner`**: Generates serial vs parallel duration estimates and ASCII stage diagrams.
- **`WorkflowRunner`**: Executes workflows with configurable per-step retries and automatic resume.
