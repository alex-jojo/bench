# Produce Tuning-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by directly executing the `tune_unit` tool when all prerequisites are already satisfied in starting_stock.

## Possible Strategies
1. Verify starting_stock contains all prerequisites for `tune_unit` (form_core, activate_joint, shape_joint, assemble_unit, treat_core).
2. Execute `tune_unit` directly using the available inputs.
3. Submit the completed product via `finish_work_order`.

## Retrieved Lessons
- **dependency-w06-r17**: Direct execution of `tune_unit` is valid when all prerequisites are explicitly met in starting_stock.
- **dependency-w06-r07**: The sequence `shape_joint → calibrate_bench → tune_unit` works when starting_stock includes required inputs.
- **dependency-w06-r13**: `assemble_unit` is not a prerequisite for `tune_unit` in this configuration.

## Execution Checklist
- **Confirm starting_stock includes**: `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `treat_core` (as stated in task_instruction).
- **Execute**: `tune_unit` (produces `output:tune_unit`).
- **Verify**: Check `available_outputs` contains `output:tune_unit` via `inspect`.
- **Submit**: Use `finish_work_order` to complete the work order.

## Cautions
- Missing any prerequisite (e.g., `form_core`) will permanently scrap the workpiece.
- `tune_unit` is single-use; repeating it after success ends the order.
- This strategy assumes starting_stock is fully populated as described in task_instruction. Adjust if inputs are missing.

Current observations and environment feedback always override this skill.