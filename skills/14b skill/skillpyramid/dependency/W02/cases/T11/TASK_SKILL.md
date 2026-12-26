# Product Delivery Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and deliver a qualified product by validating prerequisites for each processing step and leveraging existing starting_stock outputs.

## Possible Strategies
Follow the observed sequence for product assembly: validate prerequisites → activate joint → shape joint → calibrate bench → assemble unit → deliver. Reuse existing treated/formed core outputs from starting_stock to avoid redundant processing.

## Retrieved Lessons
- **process-with-prerequisite-validation**: Always validate required inputs before executing tools to prevent irreversible workpiece failure.
- **validate-prerequisites**: Confirm all tool inputs are present in available_outputs before execution.
- **dependency-w02-r05**: Use starting_stock validation to skip redundant steps (e.g., form_core is already present).
- **dependency-w02-r03**: Execute activate_joint only after confirming no conflicting outputs exist.

## Execution Checklist
1. [reuse skill: validate-prerequisites] to confirm no missing inputs for activate_joint
2. Execute `activate_joint` to produce `output:activate_joint` (consumes 1 work unit and 1 call)
3. [reuse skill: validate-prerequisites] to confirm `output:activate_joint` is available for shape_joint
4. Execute `shape_joint` to produce `output:shape_joint` (consumes 1 work unit and 1 call)
5. [reuse skill: validate-prerequisites] to confirm no missing inputs for calibrate_bench
6. Execute `calibrate_bench` to produce `output:calibrate_bench` (consumes 1 work unit and 1 call)
7. [reuse skill: validate-prerequisites] to confirm all prerequisites for assemble_unit (requires `output:shape_joint`, `output:calibrate_bench`, and existing `output:form_core`/`output:treat_core`)
8. Execute `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit and 1 call)
9. [reuse skill: validate-prerequisites] to confirm all delivery prerequisites are met (requires `output:assemble_unit`, `output:form_core`, `output:treat_core`)
10. Use `deliver` to submit the product (no work unit cost)

## Cautions
- Avoid repeating completed operations (e.g., re-running `form_core` after it's already in starting_stock would scrap the workpiece).
- Strictly validate prerequisites before each processing step to prevent irreversible failure.
- Monitor work_units (currently 24 available) to ensure sufficient resources for all steps.
- Do not assume outputs are available; always use `inspect` to verify availability after each step.

Current observations and environment feedback always override this skill.