# Sequential Core-Processing for Qualified Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a reusable workflow for assembling a qualified product through sequential core-processing steps, starting from the pre-existing treated core output.

## Possible Strategies
Follow a fixed-sequence core-processing workflow: form the core, shape the joint, assemble the unit, calibrate the bench, tune the unit, package the product, and deliver it. Ensure all required outputs are generated and validated.

## Retrieved Lessons
- **sequential-core-processing-workflow**: Standardized sequence of core-processing steps (treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver).
- **sequential-core-processing-schema**: Framework for validating all required outputs in the acceptance rule.
- **sequential-core-processing-workflow-for-qualified-product-assembly**: Ensures all intermediate outputs (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are present for delivery.

## Execution Checklist
1. **form_core**: Run the core-forming station to produce the formed core output (requires treated core from starting stock).
2. **shape_joint**: Run the joint-shaping station to produce the shaped joint output (requires activate_joint, which must be generated via activate_joint tool).
3. **assemble_unit**: Run the assembly station to produce the assembly-station output (requires form_core and shape_joint).
4. **calibrate_bench**: Run fixture calibration to produce the calibrated fixture output.
5. **tune_unit**: Run the tuning station to produce the tuning-station output.
6. **package_unit**: Run the packaging station to produce the packaging-station output.
7. **deliver**: Submit the assembled product for delivery acceptance.

## Cautions
- Ensure all prerequisites are met before proceeding (e.g., activate_joint must be generated for shape_joint).
- Verify that all required outputs (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are present in available_outputs.
- Avoid redundant processing to prevent work unit exhaustion.
- Confirm the product meets acceptance criteria before submission.