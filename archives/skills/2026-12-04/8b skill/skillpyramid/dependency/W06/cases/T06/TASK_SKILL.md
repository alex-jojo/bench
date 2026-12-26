# Produce and Deliver Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product by completing all required processing steps and submitting it for delivery using the `deliver` tool.

## Possible Strategies
Leverage pre-existing core and joint components to minimize redundant processing. Execute missing steps in an optimized sequence to ensure all delivery requirements are met.

## Retrieved Lessons
- **dependency-w06-r09**: Sequential processing requires calibrate_bench, tune_unit, and package_unit after core/joint components are ready.
- **dependency-w06-r05**: Assembly-station output is already present, so focus on missing calibration, tuning, and packaging.
- **dependency-w06-r01**: Reuse shaped joint from starting_stock for treated core production (already satisfied).
- **dependency-w06-r09**: Final delivery requires all outputs: assemble_unit (present), calibrate_bench, tune_unit, package_unit, and starting_stock items (form_core, treat_core, activate_joint).

## Execution Checklist
1. **Verify Starting Stock**: Confirm `form_core`, `treat_core`, `activate_joint`, `assembly-station`, and `shape_joint` are available (already present).  
2. **Calibrate Fixture**: Run `calibrate_bench` to produce `output:calibrate_bench` (required for tuning).  
3. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit` (requires `calibrate_bench` output).  
4. **Package Unit**: Run `package_unit` to produce `output:package_unit` (requires all prior outputs).  
5. **Deliver Product**: Use `deliver` to submit the final product after verifying all required outputs are available in `available_outputs`.

## Cautions
- **Single-Use Constraints**: Repeating any step after success will scrap the workpiece.  
- **Resource Limits**: Monitor work units (24 available) and ensure no steps exceed remaining calls (32).  
- **Order Dependency**: `calibrate_bench` must precede `tune_unit`, and `package_unit` requires all prior outputs.  
- **Submission Tool**: Use `deliver` for product delivery; `finish_work_order` is not required here.