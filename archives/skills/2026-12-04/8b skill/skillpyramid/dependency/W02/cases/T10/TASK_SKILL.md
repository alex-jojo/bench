# Product Delivery Workflow with Sequential Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing required processing steps with prerequisite validation, ensuring all outputs are available before submission.

## Possible Strategies
1. Validate starting_stock contains `output:treat_core` (already present)
2. Execute `form_core` to create formed core from treated core
3. Sequentially process `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit`
4. Inspect final outputs to confirm completion
5. Submit delivery using `deliver` tool

## Retrieved Lessons
- **dependency-w02-r02**: Directly form core when treated core is available
- **sequential-prerequisite-validation**: Enforce strict sequential execution with input-output dependencies
- **dependency-w02-r08**: Delivery workflow requires shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit sequence

## Execution Checklist
1. **Confirm treated core availability** (already in starting_stock)
2. **Execute `form_core`** (requires `output:treat_core` from starting_stock)
3. **Run `shape_joint`** (requires `output:form_core` from previous step)
4. **Calibrate bench** (`calibrate_bench` requires no additional inputs)
5. **Assemble unit** (requires `output:form_core` and `output:shape_joint`)
6. **Tune unit** (requires `output:assemble_unit`)
7. **Package unit** (requires `output:assemble_unit` and `output:tune_unit`)
8. **Inspect available_outputs** to confirm all required outputs are present
9. **Submit delivery** using `deliver` tool when all acceptance rule outputs are completed

## Cautions
- Assumes starting_stock contains `output:treat_core` (explicitly stated)
- Requires 6 processing steps (6 work units) and 32 calls
- Failure at any step permanently scraps the workpiece
- Submission via `deliver` is required for product delivery
- Ensure all outputs are available before submission to avoid rejection