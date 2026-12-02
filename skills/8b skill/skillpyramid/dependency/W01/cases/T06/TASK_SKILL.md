# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:calibrate_bench` by directly executing the `calibrate_bench` tool when the `activated_joint` is available in starting stock and no additional prerequisites are required.

## Possible Strategies
1. Confirm `activated_joint` is present in starting stock
2. Execute `calibrate_bench` tool to generate `output:calibrate_bench`
3. Verify output availability via inspection
4. Submit using `finish_work_order` when requirements are met

## Retrieved Lessons
- **dependency-w01-r06**: Direct single-output processing applies to `calibrate_bench` when no prerequisites are listed in acceptance rules
- **direct-single-output-processing**: Execute dedicated tool (`calibrate_bench`) for standalone calibration tasks
- **dependency-w01-r11**: Requires `activated_joint` from starting stock (already present) and `calibrated_fixture` output (produced by this skill)

## Execution Checklist
- Confirm `activated_joint` is available in starting stock (already present)
- Execute `calibrate_bench` tool to produce `output:calibrate_bench`
- Use `inspect` to verify `output:calibrate_bench` appears in `available_outputs`
- Submit using `finish_work_order` when output is confirmed

## Cautions
- Ensure no additional prerequisites are required for `calibrate_bench` (tool description does not specify input dependencies)
- Verify `output:calibrate_bench` appears in `available_outputs` before submission
- No other processing steps are needed since starting stock contains required input
- Limited to single-output processing without sequential dependencies

Current observations and environment feedback always override this skill.