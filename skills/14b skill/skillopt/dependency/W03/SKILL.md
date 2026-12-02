

## Core Processing Efficiency
Always perform the minimal sequence of operations required to achieve the target output, avoiding redundant or unnecessary processing steps that consume work units or calls.

## Submission Tool Specificity
Use the submission tool explicitly specified in the task parameters (e.g., `finish_work_order` for product acceptance, `deliver` for delivery orders) to ensure proper order completion.

## Avoid Repeating Completed Operations
Do not re-execute operations that have already been completed (as listed in episode_completed_operations). Repeating operations will scrap the workpiece and waste resources.

## Always Verify Prerequisites with Inspection
Before performing any critical processing step (especially final steps like package_unit, deliver, or tune_unit), use the inspect tool to check available_outputs and episode_completed_operations. This ensures all required prerequisites are met according to the fixed acceptance rules.
