# Product-Luma Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a manufacturing workflow to produce a qualified product-luma using pre-processed core and joint components through assembly, shaping, and packaging steps.

## Possible Strategies
1. **Sequential Processing**: Use pre-existing core (formed_core, treated_core) and joint (activated_joint) outputs to trigger shape_joint, assemble_unit, tune_unit, and package_unit in order.
2. **Minimal Redundancy**: Skip already completed steps (e.g., form_core, treat_core) since they are pre-supplied in starting_stock.
3. **Final Submission**: Use `finish_work_order` only after all required outputs (assemble_unit, shape_joint, tune_unit, package_unit) are confirmed via inspection.

## Retrieved Lessons
- **product-creation-pattern**: Follow core-joint-assembly-packaging sequence for multi-stage manufacturing.
- **dependency-w03-r09**: Pre-processed components (formed_core, treated_core, calibrated_fixture) enable direct execution of shape_joint, assemble_unit, and tune_unit.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to generate shaped_joint output (prerequisite for assembly).
2. **Assemble Unit**: Use `assemble_unit` with formed_core and calibrated_fixture (pre-supplied).
3. **Tune Unit**: Execute `tune_unit` to produce tuning-station output.
4. **Package Unit**: Run `package_unit` to finalize product packaging.
5. **Submit Product**: Use `finish_work_order` only after confirming all required outputs via `inspect`.

## Cautions
- **No Redundant Processing**: Skip `form_core`/`treat_core` as they are already present in starting_stock.
- **Work Unit Monitoring**: Ensure sufficient work units (24 available) for all steps.
- **Inspection Required**: Use `inspect` after each processing step to verify output availability.
- **Submission Timing**: Submit only when all required outputs (assemble_unit, shape_joint, tune_unit, package_unit) are confirmed.
- **Failure Handling**: Missing any output (e.g., unshaped joint) permanently scraps the workpiece.

Current observations and environment feedback always override this skill.