# Calibrate Bench for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-process-optimization to produce the calibrated fixture output (output:calibrate_bench) when the treated core output is pre-existing in starting stock.

## Possible Strategies
Directly execute the calibrate_bench tool since the required prerequisite (treated core) is already present in starting_stock, avoiding redundant operations. Submission is confirmed via finish_work_order after verification.

## Retrieved Lessons
- **dependency-w02-r06**: Confirmed that calibrate_bench directly produces the required output when executed, with no additional prerequisites needed in this context. Submission via finish_work_order is valid after output verification.
- **dependency-w02-r02**: Reinforces the importance of confirming starting_stock contents before execution to avoid unnecessary steps.

## Execution Checklist
1. Use `inspect` to confirm "output:treat_core" is present in starting_stock (as stated in the task).
2. Execute `calibrate_bench` to generate "output:calibrate_bench".
3. Use `inspect` again to verify "output:calibrate_bench" is available in available_outputs.
4. Submit via `finish_work_order` to complete the work order.

## Cautions
- Ensure no missing prerequisites for `calibrate_bench` (none are explicitly required, but verify via inspection if uncertainty exists).
- Avoid over-consumption of work_units (only 1 unit required for calibrate_bench).
- Confirm starting_stock contents before execution to prevent redundant operations.

Current observations and environment feedback always override this skill.