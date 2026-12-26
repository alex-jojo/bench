# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by assembling, calibrating, and packaging core and joint components using existing starting stock.

## Possible Strategies
1. **Shape Joint**: Use the pre-supplied activated joint to shape the joint.
2. **Assemble Unit**: Combine the formed core and activated joint into a unit.
3. **Calibrate Bench**: Prepare the fixture for final steps.
4. **Tune Unit**: Adjust the assembled unit for final quality.
5. **Package Unit**: Seal the tuned unit for delivery.
6. **Submit Product**: Finalize the product via `finish_work_order`.

## Retrieved Lessons
- **product-creation-workflow**: Core assembly sequence (treat_core → form_core) is already complete due to pre-supplied outputs.
- **dependency-w01-r05**: Core-joint integration requires `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`.
- **dependency-w01-r08**: Processing order constraints require calibration before tuning.

## Execution Checklist
- **shape_joint**: Run the joint-shaping station (requires `output:activate_joint`).
- **assemble_unit**: Combine components (requires `output:form_core` and `output:activate_joint`).
- **calibrate_bench**: Run fixture calibration (no inputs required).
- **tune_unit**: Adjust the assembled unit (requires `output:assemble_unit`).
- **package_unit**: Seal the tuned unit (requires `output:tune_unit`).
- **finish_work_order**: Submit the final product for acceptance.

## Cautions
- Ensure calibration precedes tuning to maintain component integrity.
- Verify all required outputs (`assemble_unit`, `treat_core`, `calibrate_bench`, `tune_unit`, `package_unit`) are present before submission.
- Do not repeat completed operations (e.g., `form_core` is already done).
- Use `inspect` to confirm available outputs and resource availability before proceeding.

Current observations and environment feedback always override this skill.