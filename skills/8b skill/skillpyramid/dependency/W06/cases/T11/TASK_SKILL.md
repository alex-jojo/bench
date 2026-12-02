# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core formation, joint shaping, assembly, calibration, tuning, and packaging operations.

## Possible Strategies
1. **Core Formation**: Use the pre-existing `form_core` and `treat_core` outputs from starting_stock.
2. **Joint Activation**: Activate the joint using the `activate_joint` tool to generate `shape_joint`.
3. **Assembly**: Assemble the unit using the formed core and activated joint.
4. **Calibration**: Calibrate the bench to ensure precision.
5. **Tuning**: Tune the unit to improve quality.
6. **Packaging**: Package the unit for delivery.
7. **Delivery**: Submit the final product using the `deliver` tool.

## Retrieved Lessons
- **Dependency-w06-r02**: Directly use `form_core` if `treat_core` is present, but in this case, `form_core` is already available.
- **Dependency-w06-r08**: Sequential processing is critical, with `shape_joint` preceding `assemble_unit`.
- **Dependency-w06-r09**: All outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are required for delivery.
- **Dependency-w06-r01**: Reuse `shape_joint` from `activate_joint` to avoid redundant steps.

## Execution Checklist
1. **Check Prerequisites**: Confirm `form_core` and `treat_core` are available in starting_stock.
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
3. **Shape Joint**: Use `shape_joint` with `activate_joint` to generate `output:shape_joint`.
4. **Assemble Unit**: Execute `assemble_unit` using `form_core` and `activate_joint`.
5. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
6. **Tune Unit**: Apply `tune_unit` with `assemble_unit` and `calibrate_bench`.
7. **Package Unit**: Use `package_unit` to prepare the product for delivery.
8. **Deliver**: Submit the final product using `deliver` after confirming all outputs are available.

## Cautions
- **Resource Management**: Monitor work units (24 available) and ensure no step exceeds remaining calls (32).
- **Prerequisite Checks**: Verify all inputs (e.g., `activate_joint`, `form_core`) are present before each step.
- **Single-Use Operations**: Avoid repeating completed steps to prevent workpiece scrap.
- **Order Sensitivity**: `shape_joint` must precede `assemble_unit`; reordering may fail.
- **Submission**: Use `deliver` only after all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available.

Current observations and environment feedback always override this skill.