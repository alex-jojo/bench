# Submit Qualified Product-orion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit a qualified product-orion when all required outputs are available in the starting stock and the product meets acceptance criteria.

## Possible Strategies
Verify that all required outputs (form_core, assemble_unit, shape_joint, calibrate_bench, tune_unit, package_unit) are present in the starting stock. Use the `finish_work_order` tool to submit the product once all prerequisites are confirmed.

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Sequential processing with dependencies is required, but all inputs are pre-existing in starting_stock.
- **dependency-w11-r09**: Calibrate_bench and tune_unit are required, but calibrated_fixture (output of calibrate_bench) is already present.
- **dependency-w11-r07**: Shape_joint and tune_unit are critical for product qualification, both pre-existing in starting_stock.

## Execution Checklist
1. **Check Starting Stock**: Confirm all required outputs (form_core, assemble_unit, shape_joint, calibrate_bench, tune_unit, package_unit) are present in the starting_stock.
2. **Submit Product**: Use `finish_work_order` to submit the product once all required outputs are confirmed in `available_outputs`.

## Cautions
- Ensure no missing prerequisites exist before submission.
- Verify the product meets acceptance rules by checking `available_outputs`.
- Do not repeat completed operations, as this scraps the workpiece.