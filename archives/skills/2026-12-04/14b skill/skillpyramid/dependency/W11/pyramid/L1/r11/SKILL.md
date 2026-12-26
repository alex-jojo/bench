---
name: dependency-w11-r11
description: |
  Forming the core (form_core) requires prerequisite validation before execution
---

# Forming the Core with Prerequisite Validation

## Purpose  
Identify and resolve missing prerequisites for executing the `form_core` processing step, ensuring required inputs are available before attempting core formation.

## When to Use  
When attempting to execute `form_core` and encountering a **"missing_processing_prerequisite"** error, or when verifying that all required inputs for `form_core` are explicitly present in the current state.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Required input dependencies for `form_core` (e.g., `treat_core`, `assemble_unit`, or other untested steps)  
- Starting stock status (whether prior processing has been performed)  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing `form_core` | provides: prerequisite validation]  
2. Use `inspect` to read `available_outputs` and confirm the current state of the workpiece.  
3. If any required inputs for `form_core` are missing:  
   - Execute the necessary prerequisite processing steps (e.g., `treat_core`, `assemble_unit`).  
   - Reinspect to confirm prerequisites are now satisfied.  
4. If all required inputs are present:  
   - Proceed with the `form_core` processing step.  
5. Avoid re-executing completed operations (e.g., do not rerun `form_core` if `output:form_core` is already available).  

## Verification  
- Confirm that all required inputs for `form_core` are explicitly listed in `available_outputs` after prerequisite validation.  
- Ensure no processing steps have been repeated, as this would irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not execute `form_core` if its required inputs are not explicitly present in `available_outputs`.  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before any processing step that depends on prior outputs (e.g., `assemble_unit` requires `form_core`).  

## Output  
A confirmed state where all prerequisites for `form_core` are met, enabling safe execution without irreversible failure.
