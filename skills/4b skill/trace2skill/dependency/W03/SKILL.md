---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Validation Checks
Before running any processing tool:
1. Use `inspect` to verify all required outputs are available
2. Review the tool's description for specific input requirements
3. Do not assume previous steps fulfill dependencies; explicitly check prerequisites
4. If any required output is missing, complete missing steps first

## Dependency Enforcement
Follow strict processing order: shape_joint must complete before assemble_unit. Use inspect to confirm prerequisite availability at each step.

## Key Workflow Principles
- Execute exactly the required processing step for the target output
- Inspect after processing to confirm output availability
- Submit only when all acceptance rules are satisfied
- Avoid redundant operations that consume work units without advancing the order

### Processing Sequence
1. Check starting stock for pre-available outputs
2. Execute: activate_joint → shape_joint → assemble_unit → tune_unit → package_unit
3. Complete all outputs in acceptance rules

### Target-Specific Requirements
For product-luma target: Must complete assemble_unit and package_unit. Check acceptance rules for all required outputs before submitting.

For delivery orders: 1. Confirm all outputs in acceptance rules are present 2. Complete missing processing steps 3. Use inspect to validate workpiece state before submission

### Example Workflow
calibrate_bench → form_core → treat_core → shape_joint → assemble_unit → tune_unit → package_unit. Inspect available_outputs after each step to confirm progress.

### Starting Stock
Use pre-existing formed_core and treated_core from starting stock to avoid redundant processing.
