# Sequential Core-Processing for Qualified Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product through sequential core-processing steps and submit it for delivery when all requirements are satisfied.

## Possible Strategies
Follow the fixed-sequence core-processing steps from the retrieved workflow skill, then submit the final product via the deliver tool. Key steps include core treatment, forming, shaping, assembly, calibration, tuning, packaging, and delivery.

## Retrieved Lessons
- **sequential-core-processing-workflow-for-qualified-product-assembly**: Fixed-sequence core-processing steps (treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver).
- **sequential-core-processing-schema**: Procedural framework for sequential tool-use patterns.
- **dependency-w06-r08**: Produce/qualified product target requires shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, and deliver.

## Execution Checklist
1. **calibrate_bench**: Run fixture calibration to produce calibrated fixture output (no inputs required).
2. **activate_joint**: Run joint-activation station to produce activated joint output (no inputs required).
3. **shape_joint**: Run joint-shaping station to produce shaped joint output (requires activated_joint from step 2).
4. **form_core**: Run core-forming station to produce formed core output (requires treated_core from starting stock, but starting stock is empty; this step may be skipped if inputs are unavailable).
5. **treat_core**: Run core-treatment station to produce treated core output (requires activated_joint from step 2, but starting stock is empty; this step may be skipped if inputs are unavailable).
6. **assemble_unit**: Run assembly station to produce assembly-station output (requires form_core, shape_joint, and activated_joint from steps 4 and 2).
7. **tune_unit**: Run tuning station to produce tuning-station output (no inputs required, but may be skipped if not needed for delivery).
8. **package_unit**: Run packaging station to produce packaging-station output (requires assembled_unit from step 6).
9. **deliver**: Submit the current product for delivery acceptance and end the work order (requires all outputs from steps 3, 6, 7, 8).

## Cautions
- Ensure all processing steps are completed in order; missing any step will fail delivery.
- Monitor work units and remaining calls to avoid overuse.
- If starting stock is empty, skip steps requiring inputs (e.g., treat_core, form_core) unless alternative inputs are available.
- Verify that all required outputs (shape_joint, assemble_unit, package_unit) are present in available_outputs before delivery.
- If calibrate_bench or tune_unit are not required, they may be omitted to conserve work units and calls.