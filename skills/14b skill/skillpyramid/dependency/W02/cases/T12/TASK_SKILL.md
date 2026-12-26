# Product-Luma Assembly Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified `product-luma` by validating prerequisites and executing required processing steps in optimal order, using the starting stock that includes pre-existing core and joint outputs.

## Possible Strategies
1. Validate prerequisites for each step using `validate-prerequisites` to avoid irreversible workpiece failure
2. Execute required processing steps in the sequence: `shape_joint` → `assemble_unit` → `finish_work_order`
3. Leverage pre-existing outputs from starting stock to minimize processing steps

## Retrieved Lessons
- **dependency-w02-r05** confirms the assembly sequence for `product-luma` requires `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`, but starting stock already includes `form_core`, `activate_joint`, and `calibrate_bench` outputs
- **process-with-prerequisite-validation** establishes the pattern of validating inputs before executing tools to prevent workpiece scrapping
- **validate-prerequisites** provides the core safety mechanism for checking required inputs before processing

## Execution Checklist
1. [reuse skill: validate-prerequisites] to confirm `output:activate_joint` is available for `shape_joint` execution
2. Execute `shape_joint` to produce `output:shape_joint` (consumes 1 work unit and 1 call)
3. [reuse skill: validate-prerequisites] to confirm all prerequisites for `assemble_unit` are met (requires `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`)
4. Execute `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit and 1 call)
5. Use `finish_work_order` to submit the completed `product-luma` (consumes 0 work units and 1 call)

## Cautions
- Never repeat completed operations as it will permanently scrap the workpiece
- Always validate prerequisites before executing any processing step
- Work units are limited (24 available) - prioritize essential steps
- Submission requires all product-luma acceptance rules to be satisfied, which includes successful execution of `assemble_unit`

Current observations and environment feedback always override this skill.