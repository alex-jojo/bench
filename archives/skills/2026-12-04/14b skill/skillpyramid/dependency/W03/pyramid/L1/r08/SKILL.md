---
name: dependency-w03-r08
description: |
  Provisional Skill: Assemble Qualified Product for Delivery
---

# Assemble Qualified Product for Delivery

## Purpose
Assemble a deliverable product by executing a sequence of processing steps while ensuring all prerequisites are validated before each operation

## When to Use
When assembling a product for delivery, specifically when executing the sequence activate_joint → shape_joint → assemble_unit → tune_unit → package_unit, and needing to ensure all prerequisites are met

## Inputs / Expected Context
- Starting_stock containing `output:calibrate_bench`, `output:form_core`, and `output:treat_core`
- Available_outputs from prior operations
- Episode-completed operations history
- Processing tools: activate_joint, shape_joint, assemble_unit, tune_unit, package_unit

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before any processing step | provides: validation of required outputs/dependencies]
2. Execute `activate_joint` to produce `output:activate_joint`
3. Execute `shape_joint` using `output:activate_joint` as input
4. Execute `assemble_unit` using `output:shape_joint` as input
5. Execute `tune_unit` using `output:assemble_unit` as input
6. Execute `package_unit` using `output:tune_unit` as input
7. Use `deliver` tool when all required outputs (`output:package_unit`, `output:calibrate_bench`, `output:form_core`, `output:treat_core`) are available

## Verification
Confirm all required outputs are available in starting_stock or available_outputs before executing each processing step, and that the final `deliver` tool execution succeeds

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution using the prerequisite-validation-for-processing-steps skill
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
A delivered product confirmed by the `deliver` tool after completing the required processing sequence and validating all prerequisites
