

## Core Workflow Principles
Always use the submission tool explicitly specified in the task parameters (e.g., `deliver` for product delivery, `finish_work_order` for local output targets) when the workpiece meets the target requirements.

Process operations in the sequence required by the task's acceptance rules, ensuring all prerequisites are completed before proceeding to subsequent steps.

## Output Reuse
Check starting_stock first. Reuse any pre-existing outputs listed in starting_stock before performing new processing steps.

Avoid repeating completed operations or processing steps with missing prerequisites to prevent workpiece scrapping and conserve work units.
