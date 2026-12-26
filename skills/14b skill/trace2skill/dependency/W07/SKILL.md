# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Submission Protocol
Use `deliver` only when all delivery acceptance rules are satisfied and terminal observation shows "publication_accepted" with "correct_submission": true. Use `finish_work_order` for local targets after inspection confirms completeness.


## Validation Checkpoints
- Use inspect after each processing step to validate outputs and work units
- Confirm work unit efficiency (5 units for 6 calls in optimal success case)
- Avoid redundant operations that waste resources or scrap the workpiece
- Cross-reference available_outputs with target acceptance rules


## Critical Processing Sequence
Follow this exact order: `shape_joint` → `treat_core` → `form_core` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`. Verify each step's output in available_outputs before proceeding.


## Initial Stock Verification
Check starting_stock for pre-supplied outputs (e.g., shaped joint, activated joint, form_core, treat_core) using inspect. Confirm availability in available_outputs before initiating processing.


## Submission Validation
1. Cross-check available_outputs with the target acceptance rule
2. Use `finish_work_order` only when all required outputs are present
3. Monitor work_units to ensure sufficient resources for final submission


## Direct Production Check
1. Verify starting_stock contains all required inputs for the target output
2. If direct production is possible (as in R01), execute the single required operation
3. Confirm output availability through inspection before submission


## Validation Steps
1. Confirm `package_unit` requires: `output:assemble_unit`, `output:tune_unit`, and `output:calibrate_bench`
2. Maintain a dependency map (see [Dependency Mappings](references/dependency-mappings.md))
3. Never assume outputs are available - validate through inspection first

## Pre-Submission Inspection
1. Call `inspect` to confirm available_outputs matches the target product's acceptance rules
2. Verify all required outputs (e.g., `output:package_unit`, `output:tune_unit`) are present
3. Only proceed with `finish_work_order` after inspection confirms completeness


## Critical Workflow Rules

1. **Verify Prerequisites Before Execution**: Always use the `inspect` tool to confirm required inputs for operations like `tune_unit` and `package_unit` before execution. Check available_outputs for dependencies (e.g., `assemble_unit`, `tune_unit`, `calibrate_bench`).

2. **Logical Execution Sequence**: Map required outputs to their dependencies. Execute steps in an order that ensures all prerequisites are completed first (e.g., `calibrate_bench` → `assemble_unit` → `package_unit`).

3. **Inspect After Each Step**: Use `inspect` after completing each operation to validate available resources and outputs, preventing irreversible failures from missing dependencies.


## Efficiency Checklist
1. Audit available_outputs with `inspect` before proceeding.
2. Eliminate steps not contributing to target acceptance rules.
3. Prioritize minimal calls by following task rules over assumptions.


## Target-Aligned Processing
1. Map processing steps directly to target acceptance rules (e.g., skip `form_core` if target only requires `shape_joint`).
2. Avoid redundant operations: if `treat_core` already exists, skip `form_core` unless required by the target.
3. Leverage pre-existing outputs from starting_stock (e.g., use existing `output:activate_joint` instead of reprocessing).


## Critical Validation Process
1. **Pre-Operation Inspection**: Always use the `inspect` tool to verify available_outputs matches required prerequisites for any processing step.
2. **Dependency Mapping**: Maintain a reference map (see [Dependency Mappings](references/dependency-mappings.md)) showing required input-output relationships (e.g., `form_core` requires `treat_core` output).
3. **Sequential Compliance**: Follow validated processing sequences: `shape_joint` → `treat_core` → `form_core` → `assemble_unit`/`tune_unit`.
4. **Prerequisite Checklist**: Before executing `assemble_unit`, confirm availability of: output:form_core, output:treat_core, output:shape_joint, and output:activate_joint.


## File references/dependency-mappings.md

# Dependency Mappings

**package_unit** requires:
- output:assemble_unit
- output:tune_unit
- output:calibrate_bench

**tune_unit** requires:
- output:assemble_unit
- output:form_core

**treat_core** requires:
- output:form_core

**shape_joint** requires:
- output:activate_joint

**assemble_unit** requires:
- output:form_core
- output:calibrate_bench

