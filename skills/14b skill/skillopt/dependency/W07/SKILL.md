

## Prerequisite Verification
Always use the `inspect` tool to verify available outputs and completed operations before executing any processing step. Confirm all required inputs are present in `available_outputs` and accounted for in `episode_completed_operations`. This prevents irreversible failures from missing prerequisites.

## Core Processing Principles
Always execute only the processing steps required to generate the target output, in a logical sequence that builds necessary intermediate outputs without redundancy. Avoid redundant operations that do not advance toward the task's acceptance rules.

## Resource Optimization
Check starting_stock and available_outputs before performing processing steps to avoid redundant operations. Leverage pre-existing outputs to skip unnecessary steps and conserve work units.

## Submission Protocol
Use the submission tool explicitly specified in the task (e.g., `deliver` for product delivery, `finish_work_order` for local orders) only after confirming the required output is available via `inspect` or starting_stock. Never submit without validation.
