# Activate Joint and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:activate_joint` by executing the `activate_joint` tool and submitting the result via `finish_work_order` when the target is met.

## Possible Strategies
1. **Direct Execution**: Run `activate_joint` to generate the required output since it is explicitly designed to produce `output:activate_joint` and no prerequisites are required beyond the starting stock (e.g., `treat_core` is already available).
2. **Submission**: Use `finish_work_order` to submit the product once the output is confirmed.

## Retrieved Lessons
- **product-creation-pattern**: Confirms that `activate_joint` is a standalone step for producing the target output.
- **dependency-w03-r03**: Validates that `activate_joint` is the correct tool for generating `output:activate_joint` without requiring intermediate steps.

## Execution Checklist
- **Check Starting Stock**: Ensure `treat_core` is available (already present per task instructions).
- **Run `activate_joint`**: Execute the joint-activation station to produce `output:activate_joint`.
- **Inspect**: Verify the output is available (no missing prerequisites, as per rules).
- **Submit**: Use `finish_work_order` to finalize the work order once the output is confirmed.

## Cautions
- **Prerequisite Check**: Ensure `treat_core` is present in the starting stock (explicitly stated in the task).
- **No Repeats**: Do not re-run `activate_joint` after it has been completed, as this would scrap the workpiece.
- **Resource Management**: Use work units efficiently, as each processing step consumes one unit. The available 24 units suffice for this single step.
- **Submission Timing**: Submit only after confirming `output:activate_joint` is available via `inspect` or direct confirmation.

Current observations and environment feedback always override this skill.