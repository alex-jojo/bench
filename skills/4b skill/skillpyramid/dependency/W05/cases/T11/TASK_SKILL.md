# Sequential Core-Joint Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling products using pre-existing core (treated/formed) and joint (shaped/activated) components, followed by calibration, tuning, and packaging to meet delivery requirements.

## Possible Strategies
1. **Joint Shaping**: Run `shape_joint` to create the required shaped joint from the activated joint (already available in starting stock).
2. **Core Assembly**: Use `assemble_unit` to combine the pre-existing formed core with the shaped joint.
3. **Calibration**: Perform `calibrate_bench` to ensure dimensional accuracy.
4. **Tuning**: Execute `tune_unit` to finalize product performance.
5. **Packaging**: Complete `package_unit` to prepare the product for delivery.
6. **Delivery**: Submit the final product via `deliver` when all acceptance criteria are met.

## Retrieved Lessons
- **Hierarchical-Sequential Core-Joint Assembly**: Core (treated/formed) and joint (shaped/activated) components must be processed in sequence, followed by calibration, tuning, and packaging.
- **Sequential Product Assembly**: Calibration and tuning are critical steps that must be completed before packaging and delivery.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `shape_joint` (required for assembly).
2. **Assemble Unit**: Run `assemble_unit` using the pre-existing `form_core` and newly created `shape_joint`.
3. **Calibrate Bench**: Run `calibrate_bench` to produce `calibrate_bench`.
4. **Tune Unit**: Run `tune_unit` using the assembled unit and calibration output.
5. **Package Unit**: Run `package_unit` to produce `package_unit`.
6. **Deliver**: Run `deliver` when all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.

## Cautions
- **Single-Use Processing**: Each step is irreversible; skipping or reordering steps invalidates the workpiece.
- **Resource Constraints**: Ensure sufficient work units (24 available) for all required operations.
- **Pre-Existing Outputs**: The `form_core` (formed core) is already available, so no need to re-run `form_core`.
- **Delivery Condition**: Only use `deliver` when all acceptance rule outputs are present in `available_outputs`.

Current observations and environment feedback always override this skill.