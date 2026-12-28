# Product-Nova Manufacturing Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute core formation, joint shaping, assembly, calibration, tuning, and packaging processes to produce a qualified product-nova using pre-supplied treated core and required outputs.

## Possible Strategies
1. Use `form_core` to generate `output:form_core` from pre-supplied `output:treat_core`.
2. Execute `shape_joint` after `output:activate_joint` (pre-supplied).
3. Assemble unit using `assemble_unit` after core and joint shaping.
4. Calibrate bench with `calibrate_bench` following assembly.
5. Tune unit via `tune_unit` after calibration.
6. Package unit with `package_unit` after tuning.
7. Submit via `finish_work_order` when all outputs meet acceptance criteria.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequential processing order for core treatment, formation, joint shaping, assembly, calibration, tuning, and packaging.
- **dependency-w08-r09**: Product-nova requires `assemble_unit`, `calibrate_bench`, `shape_joint`, and `tune_unit` along with pre-supplied `treat_core` and `activate_joint`.
- **dependency-w08-r07**: Final submission via `finish_work_order` confirms product qualification when all required outputs are present.

## Execution Checklist
1. **Form Core**: Run `form_core` to generate `output:form_core` (requires `output:treat_core` from starting stock).
2. **Shape Joint**: Execute `shape_joint` (requires `output:activate_joint` from starting stock).
3. **Assemble Unit**: Use `assemble_unit` after `form_core` and `shape_joint` are completed.
4. **Calibrate Bench**: Run `calibrate_bench` following assembly.
5. **Tune Unit**: Execute `tune_unit` after calibration.
6. **Package Unit**: Use `package_unit` after tuning.
7. **Submit**: Call `finish_work_order` when all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.

## Cautions
- **No Redundancy**: Do not reprocess already completed outputs (e.g., `form_core`).
- **Prerequisite Check**: Verify all inputs are available before executing each step.
- **Resource Limits**: Monitor work units (24 available) and avoid overuse.
- **Submission Timing**: Use `finish_work_order` only when all outputs meet acceptance criteria, not prematurely.
- **Order Dependency**: Steps must follow the sequence outlined in the workflow; skipping or reordering may fail acceptance.