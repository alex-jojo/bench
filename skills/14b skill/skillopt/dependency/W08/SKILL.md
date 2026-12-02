

## Prerequisite Validation
Always verify that all required inputs for a processing tool are available in `available_outputs` before executing it. Use the `inspect` tool to check current state if uncertain.

## State Inspection
Before executing any processing step, use the `inspect` tool to confirm available outputs and completed operations. This ensures alignment with the current workpiece state and prevents irreversible failures.

## Submission Tool Specificity
Always use the submission tool explicitly designated in the task (e.g., `deliver` for delivery orders, `finish_work_order` for local orders) when the workpiece meets requirements.

## Dependency Ordering
Process tools in an order that satisfies all dependencies. For example, `form_core` must precede `treat_core`, and `assemble_unit` must precede `tune_unit` or `package_unit` where applicable.
