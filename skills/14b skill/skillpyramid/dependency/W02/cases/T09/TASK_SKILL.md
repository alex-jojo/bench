# Product Delivery with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a product delivery workflow by sequentially processing core formation, joint activation, assembly, and packaging while validating prerequisites at each step to prevent workpiece failure.

## Possible Strategies
Follow the validated sequence: form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → package_unit → deliver, with prerequisite validation before each tool execution.

## Retrieved Lessons
- **validate-prerequisites**: Confirm all required inputs are present in available_outputs before executing any tool to avoid irreversible workpiece failure.
- **dependency-w02-r08**: Ensure assembly and packaging steps follow strict prerequisite validation rules to maintain workflow integrity.

## Execution Checklist
1. Validate prerequisites for `form_core` (no inputs required) using `inspect` to confirm no prior processing exists.
2. Execute `form_core` to produce `output:form_core` (consumes 1 work unit).
3. Validate prerequisites for `activate_joint` (requires `output:form_core`).
4. Execute `activate_joint` to produce `output:activate_joint` (consumes 1 work unit).
5. Validate prerequisites for `shape_joint` (requires `output:activate_joint`).
6. Execute `shape_joint` to produce `output:shape_joint` (consumes 1 work unit).
7. Validate prerequisites for `calibrate_bench` (no inputs required).
8. Execute `calibrate_bench` to produce `output:calibrate_bench` (consumes 1 work unit).
9. Validate prerequisites for `assemble_unit` (requires `output:calibrate_bench` and `output:shape_joint`).
10. Execute `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit).
11. Validate prerequisites for `package_unit` (requires `output:assemble_unit`).
12. Execute `package_unit` to produce `output:package_unit` (consumes 1 work unit).
13. Use `deliver` to submit the completed product (no work units consumed).

## Cautions
- Repeating any completed operation will permanently scrap the workpiece.
- Ensure sufficient work units remain for all required steps (minimum 6 units needed for this sequence).
- Always validate prerequisites before executing a tool using `inspect` to confirm required inputs are available.
- Deliver must be called only after `package_unit` completes successfully.

Current observations and environment feedback always override this skill.