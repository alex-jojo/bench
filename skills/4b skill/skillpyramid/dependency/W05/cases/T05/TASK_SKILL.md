# Tune-Station Output Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`tune_unit`) using pre-supplied core and joint components, ensuring all required processing steps are executed efficiently.

## Possible Strategies
1. Confirm all pre-supplied components (assembly-station, treated core, formed core, shaped joint, activated joint) are available.
2. Execute `calibrate_bench` to ensure dimensional accuracy before tuning.
3. Run `tune_unit` to finalize product performance.
4. Submit the completed product via `finish_work_order`.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Leverage pre-supplied components to avoid redundant steps.
- **sequential-product-assembly**: Directly execute tuning after necessary calibration.

## Execution Checklist
1. **Check Pre-Supplied Components**: Confirm `assemble_unit`, `treat_core`, `form_core`, `shape_joint`, and `activate_joint` are available (already present per starting stock).
2. **Run Calibration**: Execute `calibrate_bench` to meet dimensional accuracy requirements.
3. **Execute Tuning**: Run `tune_unit` to produce the required output.
4. **Submit Product**: Use `finish_work_order` to end the work order after successful tuning.

## Cautions
- **Resource Constraints**: Ensure sufficient work units (24 available) for calibration and tuning.
- **Prerequisite Checks**: Verify `calibrate_bench` is executed before `tune_unit` to avoid missing prerequisites.
- **Submission**: Only use `finish_work_order` after all required outputs (`tune_unit`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.