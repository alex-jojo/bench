# Product Delivery Sequential Operations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the required processing steps in the correct order to produce and deliver a qualified product, ensuring all outputs in the acceptance rule are fulfilled.

## Possible Strategies
1. Start with the available `treated_core` and perform `form_core` to generate the `form_core` output.
2. Assemble the unit using `assemble_unit`.
3. Activate the joint using `activate_joint` to produce `activated_joint`.
4. Shape the joint using `shape_joint` to generate `shaped_joint`.
5. Calibrate the bench using `calibrate_bench` to produce `calibrated_bench`.
6. Tune the unit using `tune_unit` to generate `tuned_unit`.
7. Package the unit using `package_unit` to produce `packaged_unit`.
8. Submit the product for delivery using `deliver`.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: All outputs in the acceptance rule must be present for successful delivery.
- **dependency-w11-r07**: The sequence of `shape_joint`, `calibrate_bench`, and `tune_unit` is critical for product validation.
- **dependency-w11-r02**: `form_core` requires `treated_core` as input, which is available in the starting stock.

## Execution Checklist
1. **form_core**: Run the core-forming station to produce `form_core` (requires `treated_core` from starting stock).
2. **assemble_unit**: Run the assembly station to produce `assemble_unit` (requires `form_core`).
3. **activate_joint**: Run the joint-activation station to produce `activated_joint`.
4. **shape_joint**: Run the joint-shaping station to produce `shaped_joint` (requires `activated_joint`).
5. **calibrate_bench**: Run the fixture calibration to produce `calibrated_bench`.
6. **tune_unit**: Run the tuning station to produce `tuned_unit`.
7. **package_unit**: Run the packaging station to produce `packaged_unit`.
8. **deliver**: Submit the product for delivery acceptance using the `deliver` tool.

## Cautions
- Ensure each step is performed in the correct order to avoid missing prerequisites.
- Do not skip steps that are part of the acceptance criteria (e.g., `form_core`, `assemble_unit`).
- Verify that all required outputs (`form_core`, `assemble_unit`, `shaped_joint`, `calibrated_bench`, `tuned_unit`, `packaged_unit`) are present in `available_outputs` before submission.
- Use `inspect` to confirm the presence of all required outputs and remaining resources before final submission.