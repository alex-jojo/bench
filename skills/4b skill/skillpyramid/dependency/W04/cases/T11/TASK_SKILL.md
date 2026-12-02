# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential toolchain workflow to assemble, tune, and deliver a qualified product using pre-existing core and joint components.

## Possible Strategies
1. **Assemble Unit**: Use the pre-existing treated core and activated joint to produce the assembled unit.
2. **Tune Unit**: Apply tuning to the assembled unit to generate the tuned unit output.
3. **Package Unit**: Package the tuned unit to produce the packaged unit output.
4. **Deliver**: Submit the packaged unit for delivery acceptance.

## Retrieved Lessons
- **Sequential Toolchain Execution**: Follow the order of operations to ensure all required outputs are generated (assemble_unit → tune_unit → package_unit).
- **Pre-Existing Outputs**: Leverage starting stock (treated core, activated joint, formed core) to avoid redundant processing.
- **Single-Product Workflow**: Focus on minimal steps to meet delivery requirements without unnecessary operations.

## Execution Checklist
1. **Verify Starting Stock**: Confirm treated core, activated joint, and formed core are available.
2. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`.
3. **Inspect**: Confirm `assemble_unit` is available in `available_outputs`.
4. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
5. **Inspect**: Confirm `tune_unit` is available in `available_outputs`.
6. **Package Unit**: Run `package_unit` to produce `output:package_unit`.
7. **Inspect**: Confirm `package_unit` is available in `available_outputs`.
8. **Deliver**: Use `deliver` to submit the product for acceptance.

## Cautions
- Ensure all prerequisite outputs are available before proceeding to the next step.
- Avoid redundant operations on completed outputs (e.g., re-running `assemble_unit` after it has been completed).
- If `inspect` reveals missing prerequisites, the work order will be scrapped.
- The `deliver` tool must be used only when all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are present.