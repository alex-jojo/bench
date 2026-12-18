# Produce and Deliver Qualified Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product by executing sequential processing steps using available tools, validating outputs via inspection, and submitting for delivery when all requirements are met.

## Possible Strategies
1. Confirm the presence of `output:treat_core` from starting_stock.
2. Execute `form_core` to generate `output:form_core` (required for subsequent steps).
3. Execute `shape_joint` and `activate_joint` to create joint components.
4. Assemble the unit using `assemble_unit`.
5. Calibrate the bench using `calibrate_bench` before tuning.
6. Tune the unit with `tune_unit`.
7. Package the unit using `package_unit`.
8. Inspect available_outputs to verify all required outputs are present.
9. Submit the product for delivery using the `deliver` tool.

## Retrieved Lessons
- **direct-core-formation**: Use `form_core` when `treat_core` is present in starting_stock.
- **dependency-w10-r09**: Sequential processing requires `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` before delivery.
- **dependency-w10-r19**: Validate all required outputs in `available_outputs` before using `deliver`.

## Execution Checklist
1. **Confirm `treat_core` availability** (already in starting_stock).
2. **Execute `form_core`** (produces `output:form_core`).
3. **Execute `shape_joint`** (produces `output:shape_joint`).
4. **Execute `activate_joint`** (produces `output:activate_joint`).
5. **Execute `assemble_unit`** (produces `output:assemble_unit`).
6. **Execute `calibrate_bench`** (produces `output:calibrate_bench`).
7. **Execute `tune_unit`** (produces `output:tune_unit`).
8. **Execute `package_unit`** (produces `output:package_unit`).
9. **Inspect `available_outputs`** to confirm all required outputs are present.
10. **Submit for delivery** using `deliver` when all outputs meet acceptance rules.

## Cautions
- Ensure `form_core` is executed even if `treat_core` is present (as it is a separate step).
- Avoid skipping `calibrate_bench` before `tune_unit` (calibration is required for tuning).
- Do not use `finish_work_order` unless all outputs are explicitly validated.
- Monitor remaining work units and calls to avoid exceeding limits.