# Sequential Processing for Product-Nova

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized task schema for executing ordered processing steps to produce a qualified product-nova, ensuring all intermediate outputs are generated before final submission.

## Possible Strategies
1. **Shape the Joint**: Use the pre-supplied activated joint to generate a shaped joint via the `shape_joint` tool.
2. **Assemble the Unit**: Combine the treated core (from starting stock) with the shaped joint using the `assemble_unit` tool.
3. **Calibrate the Bench**: Run the calibration station to produce a calibrated fixture output.
4. **Tune the Unit**: Process the assembled unit to achieve the required tuning via the `tune_unit` tool.
5. **Package the Unit**: Use the packaging station to prepare the final product for delivery.
6. **Submit the Product**: Finalize the work order via `finish_work_order` once all outputs are validated.

## Retrieved Lessons
- **Sequential Processing Pattern**: Ensure steps follow the required order to avoid reprocessing or missing prerequisites.
- **Dependency-w08-r07**: Product-nova requires `shape_joint`, `assemble_unit`, `calibrate_bench`, and `tune_unit` as critical steps.
- **Dependency-w08-r01**: The `treat_core` output is pre-supplied, eliminating the need for additional core processing.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint` from starting stock).
2. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (requires `output:treat_core` and `output:shape_joint`).
3. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
4. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
5. **Package Unit**: Run `package_unit` to produce `output:package_unit`.
6. **Submit**: Use `finish_work_order` to end the work order once all required outputs are validated.

## Cautions
- **No Repeats**: Do not reprocess completed steps (e.g., `shape_joint` after it’s already available).
- **Order Sensitivity**: Reordering steps (e.g., `assemble_unit` before `calibrate_bench`) may invalidate acceptance criteria.
- **Resource Check**: Ensure sufficient work units (24 available) and release candidates (1) for all steps.
- **Validation**: Use `inspect` to confirm all outputs are present before submission.

Current observations and environment feedback always override this skill.