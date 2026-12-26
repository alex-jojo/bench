# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela by sequentially executing core-joint integration, tuning, and packaging steps using pre-existing core and joint components from starting_stock.

## Possible Strategies
1. Confirm starting_stock contains required inputs (treated_core, formed_core, activated_joint)
2. Execute shape_joint to generate shaped joint (using activated_joint)
3. Assemble_unit with formed_core and shaped joint
4. Calibrate_bench to prepare for tuning
5. Tune_unit on assembled unit
6. Package_unit to finalize product
7. Submit via finish_work_order

## Retrieved Lessons
- **Sequential Processing**: Core-joint integration must precede tuning and packaging (from sequential-processing-for-product-delivery)
- **Submission Dependency**: Use finish_work_order instead of deliver when target is product-vela (from dependency-w05-r20)
- **Input Validation**: Ensure all required outputs are available before final submission (from dependency-w05-r10)

## Execution Checklist
- **Confirm Inputs**: Verify starting_stock includes treated_core, formed_core, and activated_joint
- **Shape Joint**: Run `shape_joint` (requires `output:activate_joint`)
- **Assemble Unit**: Execute `assemble_unit` (requires `output:form_core` and `output:shape_joint`)
- **Calibrate Bench**: Run `calibrate_bench` (required for tuning)
- **Tune Unit**: Execute `tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`)
- **Package Unit**: Run `package_unit` (requires all prior outputs)
- **Final Submission**: Use `finish_work_order` to submit completed product-vela

## Cautions
- Starting_stock already contains treated_core and formed_core; do not reprocess
- Ensure all operations are executed once only to avoid workpiece scrap
- Monitor remaining_calls (32) and work_units (24) to avoid exceeding limits
- Submission requires complete product-vela outputs (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit)
- If any step fails, inspect available_outputs and retry missing prerequisites