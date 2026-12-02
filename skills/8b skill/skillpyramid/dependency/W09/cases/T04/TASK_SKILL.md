# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` (tuning-station output) by completing required processing steps when `output:treat_core`, `output:activate_joint`, and `output:form_core` are already available in starting stock.

## Possible Strategies
1. Execute `shape_joint` to generate `output:shape_joint` (required for tuning).
2. Execute `calibrate_bench` to generate `output:calibrate_bench` (required for tuning).
3. Execute `tune_unit` using all completed outputs.
4. Submit via `finish_work_order` to confirm delivery acceptance.

## Retrieved Lessons
- **dependency-w09-r07**: The tuning-station output requires sequential processing of `shape_joint`, `calibrate_bench`, and `tune_unit` after core treatment and joint activation.
- **treat-core-operation**: The `output:treat_core` is already present in starting stock, eliminating the need for redundant treatment.
- **dependency-w09-r15**: Core treatment and calibration are prerequisites for tuning, but these are already fulfilled in this context.

## Execution Checklist
- **Confirm prerequisites**: Ensure `output:shape_joint` and `output:calibrate_bench` are not already completed (initial observation states all other processing is unperformed).
- **Execute `shape_joint`**: Run the joint-shaping station to produce `output:shape_joint`.
- **Execute `calibrate_bench`**: Run the fixture calibration station to produce `output:calibrate_bench`.
- **Execute `tune_unit`**: Run the tuning station using all completed outputs (`output:form_core`, `output:activate_joint`, `output:treat_core`, `output:shape_joint`, `output:calibrate_bench`) to generate `output:tune_unit`.
- **Submit via `finish_work_order`**: Finalize the work order to confirm the tuning-station output meets the target.

## Cautions
- **Work unit constraints**: 3 processing steps (shape_joint, calibrate_bench, tune_unit) will cost 3 work units, leaving 21 units remaining (sufficient for this task).
- **No redundant steps**: Avoid repeating `treat_core` or `activate_joint` as they are already in starting stock.
- **Order dependency**: `shape_joint` and `calibrate_bench` must complete before `tune_unit` can succeed.
- **Submission tool**: Use `finish_work_order` instead of `deliver` as specified in the initial observation.

Current observations and environment feedback always override this skill.