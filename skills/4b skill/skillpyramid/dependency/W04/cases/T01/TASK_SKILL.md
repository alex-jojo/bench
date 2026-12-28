# Product-Solis Validation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential tool operations to generate required outputs for product-solis, ensuring all dependencies are met and final submission is valid.

## Possible Strategies
1. Process core components (form_core → treat_core) using pre-supplied raw materials.
2. Shape and activate joints (shape_joint → activate_joint).
3. Assemble core/joint components via assemble_unit.
4. Calibrate fixtures (calibrate_bench) for tuning.
5. Optimize components with tune_unit.
6. Package final product via package_unit.
7. Submit via finish_work_order when all outputs are validated.

## Retrieved Lessons
- **product-processing-workflow**: Follow core → joint → assembly → calibration → tuning → packaging sequence.
- **sequential-product-validation-workflow**: Validate outputs at each step before proceeding.
- **dependency-w04-r07**: Use tune_unit directly if calibrated_fixture is available.

## Execution Checklist
1. **Form Core**: Run `form_core` (requires `treated_core` from starting stock).
2. **Activate Joint**: Run `activate_joint` (requires unprocessed joint input).
3. **Shape Joint**: Run `shape_joint` (requires activated joint output).
4. **Assemble Unit**: Run `assemble_unit` (combines core and joint components).
5. **Calibrate Bench**: Run `calibrate_bench` (required for `tune_unit`).
6. **Tune Unit**: Run `tune_unit` (requires `calibrated_fixture` from step 5).
7. **Package Unit**: Run `package_unit` (final packaging step).
8. **Submit**: Call `finish_work_order` only after all outputs are validated via `inspect`.

## Cautions
- Missing any step in sequence invalidates product qualification.
- Work units are limited; avoid redundant operations.
- `inspect` must confirm success of each step before proceeding.
- `finish_work_order` is the only valid submission tool for this target.
- Do not skip `calibrate_bench` or `tune_unit` unless explicitly allowed by acceptance rules (not observed here).