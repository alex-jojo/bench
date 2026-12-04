

## Core Workflow Principles
Always perform the minimal necessary processing steps to achieve the required output, avoiding redundant operations that waste work units or calls. Reuse existing outputs from starting_stock or available_outputs to conserve resources.

## Submission Protocol
Use the specified submission tool (e.g., `finish_work_order` or `deliver`) only after confirming all required outputs are present in available_outputs. Verify target requirements match the current workpiece state before submission.

## Avoid Reprocessing Completed Operations
Check `episode_completed_operations` via inspection before attempting any processing step. If the operation is already listed as completed, skip it to prevent irreversible failure.

## Always Verify Prerequisites with Inspection
Before performing any processing step, use the `inspect` tool to confirm all required inputs are available in `available_outputs`, that the operation hasn't been completed previously, and that dependencies from `starting_stock` are properly inferred using applicable rules.
