# Product Delivery Workflow with Pre-Formed Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by completing missing processing steps using pre-formed core and joint components.

## Possible Strategies
1. Execute missing steps in this order: assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
2. Verify prerequisites are met before each operation
3. Use inspection to validate intermediate outputs

## Retrieved Lessons
- **Core Formation First**: `form_core` must precede `assemble_unit` (already satisfied by starting stock)
- **Joint Activation Dependency**: `shape_joint` requires `activate_joint` (already present)
- **Assembly Prerequisites**: `assemble_unit` depends on `shape_joint` and `form_core` (both present)
- **Calibration Before Tuning**: `calibrate_bench` must occur before `tune_unit`
- **Packaging Final Step**: `package_unit` is required for delivery acceptance

## Execution Checklist
1. **Confirm Starting Stock**:
   - Check `treat_core` (already present)
   - Check `form_core` (already present)
   - Check `activate_joint` (already present)
   - Check `shape_joint` (already present)

2. **Execute Missing Steps**:
   - Run `assemble_unit` (requires `shape_joint` and `form_core`)
   - Run `calibrate_bench` (no prerequisites beyond starting stock)
   - Run `tune_unit` (requires `assemble_unit` and `calibrate_bench`)
   - Run `package_unit` (requires all prior outputs)

3. **Final Submission**:
   - Run `deliver` (requires all outputs except `treat_core` and `form_core`)

## Cautions
- Monitor work_units: 4 units will be consumed (assemble_unit:1, calibrate_bench:1, tune_unit:1, package_unit:1)
- Ensure no redundant operations (e.g., repeating `form_core` would scrap the workpiece)
- Verify inspection reports after each step to confirm output availability
- Submit via `deliver` only after all required outputs are complete

Current observations and environment feedback always override this skill.