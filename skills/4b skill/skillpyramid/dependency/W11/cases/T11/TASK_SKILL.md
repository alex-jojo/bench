# Product Delivery Qualified Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by completing required processing steps and validating outputs against acceptance criteria.

## Possible Strategies
1. Use existing starting stock (treated_core, formed_core) to complete missing processing steps.
2. Execute required processing steps in sequence: assemble_unit, tune_unit, package_unit.
3. Validate outputs via `inspect` to ensure all required outputs are present.
4. Submit the product using the `deliver` tool when the product meets the target.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Validate all outputs in the acceptance rule before submission.
- **dependency-w11-r07**: Sequential operations (assemble_unit → tune_unit → package_unit) are critical for success.
- **product-delivery-validation-schema**: Ensure full output fulfillment through required processing steps.

## Execution Checklist
1. **assemble_unit**: Run the assembly station to produce its assembly-station output. (Requires treated_core and formed_core from starting stock)
2. **tune_unit**: Run the tuning station to produce its tuning-station output. (Requires output from assemble_unit)
3. **package_unit**: Run the packaging station to produce its packaging-station output. (Requires output from tune_unit)
4. **inspect**: Verify that all required outputs (assemble_unit, package_unit) are present in `available_outputs`.
5. **deliver**: Submit the product for delivery acceptance and end the work order.

## Cautions
- Avoid repeating operations or missing prerequisites, as this permanently scraps the workpiece.
- Manage work units efficiently, as each processing step consumes one work unit.
- Ensure all prerequisites (e.g., treated_core, formed_core) are available before starting processing steps.
- If `inspect` reveals missing outputs, re-order or re-run steps to fulfill requirements.
- The `deliver` tool can only be used when all required outputs are explicitly fulfilled.