# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step processing to produce the `output:shape_joint` when the workpiece starts with unprocessed stock.

## Possible Strategies
Directly execute the `shape_joint` tool since no prerequisites are indicated in the starting stock, as per the task instruction.

## Retrieved Lessons
- **validate-processing-prerequisites**: Ensures no redundant operations are executed and confirms required inputs are present before processing.
- **dependency-w11-r04**: Highlights the need for `output:activate_joint` as a prerequisite for `shape_joint`, but this scenario assumes no prior processing exists.
- **dependency-w11-r20**: Demonstrates direct submission when the target output is present in starting stock, but this applies only if the target is already fulfilled.

## Execution Checklist
1. Use `inspect` to confirm `available_outputs` matches the starting stock (no prior processing).
2. Validate prerequisites for `shape_joint` using `validate-processing-prerequisites` to ensure no missing dependencies.
3. Execute `shape_joint` to produce the required `output:shape_joint`.
4. Submit the completed work order using `finish_work_order`.

## Cautions
- Ensure no prior operations have been performed on the workpiece (validate via `inspect`).
- Confirm sufficient work units (minimum 1) before executing `shape_joint`.
- Avoid repeating operations that would scrap the workpiece (e.g., re-running `shape_joint` after completion).

Current observations and environment feedback always override this skill.