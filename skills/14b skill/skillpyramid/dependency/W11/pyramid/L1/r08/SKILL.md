---
name: dependency-w11-r08
description: |
  Product Delivery Workflow with Prerequisite Validation
---

# Product Delivery Workflow with Prerequisite Validation

## Purpose  
Execute a sequence of processing steps to prepare a product for delivery, ensuring all acceptance-rule outputs are generated in the correct order while reusing prerequisite validation.

## When to Use  
When delivering a product that requires multiple sequential processing steps (e.g., `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`) and requires explicit validation of prerequisites before each step.

## Inputs / Expected Context  
- Starting stock with pre-existing outputs (e.g., `output:treat_core`, `output:form_core`, `output:activate_joint`)  
- Required processing steps in a defined sequence  
- Access to the `validate-processing-prerequisites` skill for prerequisite checks  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing processing steps | provides: prerequisite validation]  
2. Confirm that all required inputs for the target processing step are explicitly listed in `available_outputs` via the validation output.  
3. Proceed with the target processing step only after validation confirms prerequisites are met.  
4. Use `inspect` post-processing to ensure outputs align with acceptance rules, avoiding redundant operations.  

## Verification  
- Confirm that the [reuse skill: validate-processing-prerequisites] output explicitly verifies all required inputs for each step are met before execution.  
- Ensure no processing steps have been repeated, as this would irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not execute a processing step if its required inputs are not explicitly present in `available_outputs`.  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before any processing step that depends on prior outputs (e.g., `assemble_unit` requires `form_core`).  

## Output  
A delivered product with all required outputs explicitly generated via the processing sequence, validated for completeness and correctness.
