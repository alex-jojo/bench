# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-product-delivery workflow to complete final assembly, tuning, and packaging steps using pre-existing core and joint outputs, then submit via delivery tool after validation.

## Possible Strategies
Execute sequential operations using the framework of ordered output generation and validation, ensuring all delivery acceptance rules are satisfied through required processing steps.

## Retrieved Lessons
- **sequential-prerequisite-fulfillment-for-product-assembly**: Confirms the need for ordered output generation and validation through inspection at each step.
- **dependency-w09-r10**: Establishes that deliver requires all outputs in the acceptance rule, including treat_core, form_core, calibrate_bench, assemble_unit, tune_unit, and package_unit.
- **dependency-w09-r05**: Demonstrates that when treat_core is pre-present, form_core and assemble_unit are necessary for product assembly.

## Execution Checklist
1. **Verify Starting Stock**: Confirm treated core, formed core, and activated joint outputs are present in starting_stock.
2. **Calibrate Bench**: If not already completed, execute `calibrate_bench` to produce `output:calibrate_bench` (required for delivery acceptance).
3. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (required for product assembly).
4. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit` (required for final product tuning).
5. **Package Unit**: Execute `package_unit` to produce `output:package_unit` (required for delivery packaging).
6. **Inspect**: Use `inspect` to confirm all required outputs (treat_core, form_core, calibrate_bench, assemble_unit, tune_unit, package_unit) are present in available_outputs.
7. **Submit**: Use `deliver` tool to submit the product once all outputs are validated.

## Cautions
- Avoid repeating completed operations (e.g., re-running `calibrate_bench`) to prevent workpiece scrapping.
- Ensure sufficient work_units remain for all required processing steps (current work_units: 24, which is sufficient).
- Verify delivery tool is the correct submission method for this product type (confirmed by initial observation).
- If any step fails, the workpiece is scrapped, and the order ends immediately.

Current observations and environment feedback always override this skill.