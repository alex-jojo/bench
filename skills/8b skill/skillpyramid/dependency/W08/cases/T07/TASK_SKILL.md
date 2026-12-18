# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing core and joint components, assembling, tuning, packaging, and submitting via the delivery tool.

## Possible Strategies
1. Use pre-existing treated_core and formed_core from starting_stock
2. Shape the activated_joint (already present) to create shaped_joint
3. Assemble_unit using form_core, shape_joint, and activate_joint
4. Complete calibration, tuning, and packaging steps
5. Submit via deliver tool for final acceptance

## Retrieved Lessons
- **product-delivery-schema**: Requires sequential processing from core preparation to delivery
- **dependency-w08-r09**: Explicit delivery workflow with calibrate_bench, tune_unit, and package_unit
- **dependency-w08-r05**: Confirms assemble_unit depends on form_core, shape_joint, and activate_joint
- **dependency-w08-r04**: Validates direct shaping from activated_joint when pre-existing

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` (requires `output:activate_joint` from starting_stock)
2. **Assemble Unit**: Run `assemble_unit` (requires `form_core`, `shape_joint`, `activate_joint`)
3. **Calibrate Bench**: Run `calibrate_bench` (required before delivery)
4. **Tune Unit**: Run `tune_unit` (required for quality assurance)
5. **Package Unit**: Run `package_unit` (required for delivery acceptance)
6. **Deliver**: Use `deliver` tool when all outputs are available

## Cautions
- Ensure all required outputs are available before submission
- Use `deliver` tool explicitly - `finish_work_order` failed in previous attempts
- Verify work unit availability (24 units sufficient for 5 processing steps)
- Do not reprocess pre-existing outputs (treat_core, form_core, activate_joint)

Current observations and environment feedback always override this skill.