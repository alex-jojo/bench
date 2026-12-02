# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` by executing the `calibrate_bench` tool when all required inputs are present in starting_stock and submit the result.

## Possible Strategies
1. **Verify Starting Stock**: Confirm that all required inputs (`output:form_core`, `output:shape_joint`, `output:activate_joint`, `output:treat_core`) are present in starting_stock.
2. **Execute Calibration**: Run the `calibrate_bench` tool directly since all prerequisites are already fulfilled.
3. **Submit Output**: Use `finish_work_order` to submit the completed calibrated fixture output.

## Retrieved Lessons
- **dependency-w08-r06**: The `calibrate_bench` workflow requires `treat_core`, `shape_joint`, and `assemble_unit` as prerequisites. However, the starting_stock already includes `output:form_core`, `output:shape_joint`, `output:activate_joint`, and `output:treat_core`, which may fulfill the required inputs.
- **dependency-w08-r15**: The `calibrate_bench` tool requires `treat_core`, `activate_joint`, `shape_joint`, and `form_core` as prerequisites, all of which are present in starting_stock.
- **dependency-w08-r12**: The `shape_joint` output is already present, eliminating the need to re-produce it.

## Execution Checklist
1. **Check Starting Stock**: Confirm `output:form_core`, `output:shape_joint`, `output:activate_joint`, and `output:treat_core` are available (already stated in starting_stock).
2. **Run Calibration**: Execute `calibrate_bench` to produce `output:calibrate_bench`.
3. **Inspect Outputs**: Use `inspect` to verify `output:calibrate_bench` is in `available_outputs`.
4. **Submit Work Order**: Use `finish_work_order` to submit the calibrated fixture output.

## Cautions
- **Prerequisite Assumption**: Assumes all required inputs are present in starting_stock. If any are missing, additional steps (e.g., `assemble_unit`) may be required.
- **Resource Limits**: Ensure `remaining_calls` and `work_units` are sufficient before executing `calibrate_bench`.
- **Single-Use Compliance**: Repeating `calibrate_bench` after success will fail due to `candidate_void`.
- **Submission Tool**: Use `finish_work_order` instead of `deliver` since the target is a local output (`output:calibrate_bench`).

Current observations and environment feedback always override this skill.