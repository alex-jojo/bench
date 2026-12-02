# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing steps to produce and deliver a qualified product using available starting stock and required tools.

## Possible Strategies
1. **Core Formation**: Run `form_core` to produce the formed core (required for subsequent steps).
2. **Joint Shaping**: Use the activated joint (already present in starting stock) to produce the shaped joint.
3. **Assembly**: Combine formed core and shaped joint to create the assembled unit.
4. **Calibration**: Ensure tuning station readiness with `calibrate_bench`.
5. **Tuning**: Refine the assembled unit using `tune_unit`.
6. **Packaging**: Prepare the final product for delivery with `package_unit`.
7. **Delivery**: Submit the packaged product via `deliver`.

## Retrieved Lessons
- **Direct Tool Application**: Use `activate_joint` and `shape_joint` directly when their inputs are confirmed in `starting_stock` (e.g., activated joint is already present).
- **Sequential Dependencies**: `form_core` must precede `shape_joint` and `assemble_unit`; `calibrate_bench` is required before `tune_unit`.
- **Packaging Final Step**: `package_unit` must occur before `deliver` to meet delivery acceptance rules.

## Execution Checklist
1. **Inspect** to confirm `activate_joint` is in `starting_stock` (already present).  
2. **Run `form_core`** to produce the formed core.  
3. **Run `shape_joint`** using the activated joint (no additional input required).  
4. **Run `assemble_unit`** with `form_core` and `shape_joint` outputs.  
5. **Run `calibrate_bench`** to ensure tuning station readiness.  
6. **Run `tune_unit`** using `assemble_unit` output and calibration.  
7. **Run `package_unit`** to prepare for delivery.  
8. **Deliver** the packaged unit via `deliver` or `finish_work_order` for local targets.  

## Cautions
- **Resource Limits**: Use 24 work units and 32 calls efficiently; avoid redundant steps.  
- **Single-Use Constraints**: Repeating any operation after success scrapes the workpiece.  
- **Prerequisite Checks**: Ensure all inputs (e.g., `form_core` for `assemble_unit`, `calibrate_bench` for `tune_unit`) are completed before proceeding.  
- **Starting Stock**: Only `activate_joint` is pre-supplied; other components (e.g., `treat_core`) must be produced if required.  

Current observations and environment feedback always override this skill.