# Product Delivery Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing of required operations to produce and deliver a qualified product when core and joint components are pre-available in starting_stock.

## Possible Strategies
1. **Verify Pre-Existing Components**: Confirm `treat_core`, `form_core`, and `activate_joint` are in `starting_stock` via `inspect`.
2. **Joint Shaping**: Run `shape_joint` using `activate_joint` as input to produce `shaped_joint`.
3. **Assembly**: Execute `assemble_unit` with `form_core` and `shaped_joint` as inputs.
4. **Calibration**: Run `calibrate_bench` to prepare the tuning station.
5. **Tuning**: Use `tune_unit` with `assemble_unit` output and `calibrate_bench` output.
6. **Packaging**: Run `package_unit` to prepare for delivery.
7. **Delivery**: Submit the packaged product via `deliver`.

## Retrieved Lessons
- **Direct Tool Application**: Use `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` directly since their prerequisites are met in `starting_stock`.
- **Sequential Dependencies**: `shape_joint` must precede `assemble_unit`, which requires `form_core` (already present). `calibrate_bench` is mandatory for `tune_unit`.
- **Submission Rule**: `deliver` is required for product delivery, with `package_unit` as a prerequisite.

## Execution Checklist
1. **Inspect** to confirm `treat_core`, `form_core`, and `activate_joint` are in `starting_stock`.  
2. **Run `shape_joint`** to produce `shaped_joint` (input: `activate_joint`).  
3. **Run `assemble_unit`** using `form_core` and `shaped_joint` outputs.  
4. **Run `calibrate_bench`** to ensure tuning station readiness.  
5. **Run `tune_unit`** with `assemble_unit` output and `calibrate_bench` output.  
6. **Run `package_unit`** to prepare for delivery.  
7. **Deliver** the product using `deliver` (input: `package_unit` output).  

## Cautions
- **Single-Use Constraint**: Repeating any operation after success scrapes the workpiece.  
- **Resource Management**: Monitor `work_units` (5 steps consume 5 units) and `remaining_calls` (7 steps).  
- **Prerequisite Checks**: Ensure `shape_joint` and `calibrate_bench` are completed before `assemble_unit` and `tune_unit`, respectively.  
- **Submission Validity**: `deliver` requires all outputs in the acceptance rule (e.g., `package_unit`).  
Current observations and environment feedback always override this skill.