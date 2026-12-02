# Sequential Core-Processing for Qualified Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-existing components and execute required processing steps to meet delivery requirements.

## Possible Strategies
1. Confirm pre-existing components (treated core, formed core, activated joint, assembly-station output, shaped joint) are available.
2. Execute required processing steps in sequence: calibrate_bench → tune_unit → package_unit.
3. Submit the final product for delivery via the 'deliver' tool.

## Retrieved Lessons
- **sequential-core-processing-workflow**: Validates the need for calibrate_bench, tune_unit, and package_unit in the sequence.
- **dependency-w06-r08**: Confirms calibrate_bench is a required step even if not in starting stock.
- **sequential-core-processing-schema**: Ensures all outputs in acceptance rules are present before delivery.

## Execution Checklist
1. **Check availability**: Ensure treated core, formed core, activated joint, assembly-station output, and shaped joint are present in available_outputs.
2. **Calibrate bench**: Run `calibrate_bench` to produce `output:calibrate_bench` (required for qualification).
3. **Tune unit**: Run `tune_unit` to produce `output:tune_unit` (final adjustment step).
4. **Package unit**: Run `package_unit` to produce `output:package_unit` (final packaging step).
5. **Deliver**: Use `deliver` to submit the qualified product for acceptance.

## Cautions
- Avoid repeating completed operations (e.g., reusing `output:assemble_unit`).
- Ensure work units are sufficient for required steps (current: 24 → 24 after calibrate_bench, 23 after tune_unit, 22 after package_unit).
- Verify all acceptance rules are met before submission. If any step fails, the workpiece is scrapped.
- The sequence must be strictly followed; deviations may invalidate the product qualification.