# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing sequential processing steps while managing work units and call limits.

## Possible Strategies
1. Execute core preparation (form_core) using the pre-existing treated core from starting_stock
2. Shape the joint using the pre-existing activate_joint from starting_stock
3. Assemble the unit with the prepared core and joint
4. Calibrate the bench to ensure precision
5. Tune the assembled unit for final adjustments
6. Package the product for delivery
7. Submit the completed product for delivery acceptance

## Retrieved Lessons
- **Dependency-w08-r09**: Requires sequential processing of form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
- **Product-delivery-schema**: Emphasizes structured processing sequence with prerequisite validation
- **Dependency-w08-r02**: Direct tool activation is valid when prerequisites (like treat_core) are already present

## Execution Checklist
1. **Confirm treated core availability** (already present in starting_stock)
2. **Run form_core** (produces output:form_core) - consumes 1 work unit
3. **Run shape_joint** (produces output:shape_joint) - consumes 1 work unit
4. **Run assemble_unit** (requires form_core, shape_joint, and activate_joint) - consumes 1 work unit
5. **Run calibrate_bench** (produces output:calibrate_bench) - consumes 1 work unit
6. **Run tune_unit** (requires calibrate_bench) - consumes 1 work unit
7. **Run package_unit** (requires assemble_unit) - consumes 1 work unit
8. **Deliver** (requires all outputs: form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, and activate_joint) - zero work unit cost

## Cautions
- **Resource limits**: 24 work units available - 7 steps will consume 7 units (17 remaining)
- **Call limits**: 32 calls available - 8 steps will use 8 calls (24 remaining)
- **Prerequisite validation**: Ensure all inputs are available before executing each tool
- **Submission tool**: Use 'deliver' as specified in the task instruction, not 'finish_work_order'
- **Single-use constraint**: Repeating steps will scrap the workpiece

Current observations and environment feedback always override this skill.