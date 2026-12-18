# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential processing workflow to produce and deliver a qualified product using pre-existing treated_core and formed_core outputs, ensuring all required outputs are generated before submission.

## Possible Strategies
1. Leverage pre-existing treated_core and formed_core from starting_stock
2. Execute tools in sequence: shape_joint → activate_joint → assemble_unit → tune_unit → package_unit
3. Validate outputs at each step using inspection
4. Submit final product via deliver tool when all requirements are met

## Retrieved Lessons
- Use direct-tool-application for steps with available inputs (shape_joint, activate_joint, assemble_unit, tune_unit, package_unit)
- Follow dependency-w12-r02's pattern for core processing with pre-existing inputs
- Adhere to dependency-w12-r08's sequential execution order for delivery
- Incorporate dependency-w12-r09's validation approach for final submission

## Execution Checklist
1. Confirm starting_stock contains treated_core and formed_core (already present)
2. Execute shape_joint using treated_core (input: output:treat_core)
3. Execute activate_joint using shaped_joint output (input: output:shape_joint)
4. Execute assemble_unit using activated_joint output (input: output:activate_joint)
5. Execute tune_unit using assembled_unit output (input: output:assemble_unit)
6. Execute package_unit using tuned_unit output (input: output:tune_unit)
7. Inspect available_outputs to verify all required outputs are present
8. Submit product for delivery using deliver tool

## Cautions
- Ensure all prerequisites are met before tool execution
- Avoid repeating operations or skipping required steps
- Monitor work unit consumption (24 units available)
- Verify inspection reports before final submission
- Do not use finish_work_order for delivery orders requiring multiple outputs
- Ensure all outputs from shape_joint, activate_joint, assemble_unit, tune_unit, and package_unit are present before delivery