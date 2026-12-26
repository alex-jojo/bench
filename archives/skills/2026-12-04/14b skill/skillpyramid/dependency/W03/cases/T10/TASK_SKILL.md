# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery workflow to produce and deliver a qualified product starting from a pre-treated core

## Possible Strategies
Validate existing treated core, sequence required assembly/treatment steps, and execute minimal necessary processing to meet delivery requirements through calibrated inspection and submission

## Retrieved Lessons
- **dependency-w03-r02**: Core output validation patterns confirm treated core is already available, eliminating need for form_core
- **prerequisite-validation-for-processing-steps**: Dependency check methodology ensures single-use processing steps are only executed when prerequisites are confirmed
- **dependency-w03-r10**: Joint activation sequencing (activate_joint → shape_joint → assemble_unit) is required to produce qualified product output

## Execution Checklist
1. [inspect] Confirm treated core is present in starting_stock and no other outputs are available
2. [prerequisite-validation-for-processing-steps] Validate activate_joint prerequisites (none required)
3. [activate_joint] Produce activated joint output
4. [prerequisite-validation-for-processing-steps] Validate shape_joint prerequisites (requires activate_joint output)
5. [shape_joint] Produce shaped joint output
6. [prerequisite-validation-for-processing-steps] Validate assemble_unit prerequisites (requires shape_joint output)
7. [assemble_unit] Produce qualified product output
8. [deliver] Submit product for delivery acceptance

## Cautions
- Avoid redundant processing of already completed steps (repeating operations scraps the workpiece)
- Ensure proper resource allocation for critical operations (24 work units available, 32 calls remaining)
- Validate all outputs before submission (use [inspect] to confirm product output availability)
- Do not assume dependencies between steps not explicitly documented in tool definitions

Current observations and environment feedback always override this skill.