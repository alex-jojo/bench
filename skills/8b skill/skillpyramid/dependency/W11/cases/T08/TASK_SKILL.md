# Product Orion Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion using pre-existing core and joint components from starting_stock, following optimized processing steps.

## Possible Strategies
1. Execute `calibrate_bench` to generate calibrated fixture (prerequisite for tuning)
2. Run `tune_unit` to refine the assembly using calibrated fixture
3. Submit the completed product-orion via `finish_work_order`

## Retrieved Lessons
- **Direct Processing**: Use `calibrate_bench` and `tune_unit` directly since prerequisites (shape_joint, formed_core, treat_core) are already in starting_stock
- **Submission Rule**: Require `finish_work_order` when product-orion acceptance rule is met with activated_joint, shape_joint, calibrate_bench, and tune_unit outputs
- **Resource Management**: Use 2 work units for processing, leaving 22 units remaining

## Execution Checklist
- **Precondition Check**: Confirm starting_stock contains treated_core, formed_core, activated_joint, and shaped_joint
- **Calibrate Bench**: Execute `calibrate_bench` to produce calibrated fixture output
- **Tune Unit**: Run `tune_unit` after calibration to refine assembly
- **Final Submission**: Use `finish_work_order` to submit product-orion when all required outputs are available

## Cautions
- **No Redundancy**: Avoid repeating steps with already present outputs (e.g., shape_joint is already in starting_stock)
- **Order Dependency**: Ensure calibration occurs before tuning as per acceptance rules
- **Resource Limit**: Monitor work_units (24 available, 2 used in this workflow)
- **Submission Validity**: Verify all product-orion acceptance rule outputs are present before final submission

Current observations and environment feedback always override this skill.