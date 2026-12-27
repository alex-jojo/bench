# Product-orion Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential assembly and packaging process to produce a qualified product-orion using pre-supplied core and joint components.

## Possible Strategies
1. Use pre-supplied treated core and activated joint to assemble the unit.
2. Calibrate the bench to ensure alignment with assembly standards.
3. Tune the assembled unit to meet qualification criteria.
4. Package the completed unit for delivery.
5. Submit the final product via `finish_work_order`.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Execute steps in a fixed order, ensuring each output is required for the next.
- **dependency-w12-r08**: Pre-supplied components (treated core, activated joint) eliminate redundant processing.
- **dependency-w12-r05**: Product-orion requires `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the pre-supplied formed core and activated joint.
2. **Calibrate Bench**: Run `calibrate_bench` to prepare for tuning.
3. **Tune Unit**: Run `tune_unit` on the assembled and calibrated unit.
4. **Package Unit**: Run `package_unit` to finalize the product.
5. **Submit for Delivery**: Use `finish_work_order` when all required outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.

## Cautions
- Ensure work_units are sufficient for all steps (4 units required).
- Do not reprocess pre-supplied outputs (e.g., `form_core`, `treat_core`).
- Verify all outputs in the product-orion acceptance rule are present before submission.
- If `inspect` reveals missing prerequisites, the workpiece is permanently invalid.