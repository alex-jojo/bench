---
name: validate-processing-prerequisites
description: |
  Verify required inputs for a processing step and prevent redundant operations
---

# Validate Processing Prerequisites

## Purpose  
Confirm that all required inputs for a processing step are explicitly present in the current workpiece state, avoiding irreversible failures from missing dependencies or redundant operations.

## When to Use  
Before executing any processing tool (e.g., `form_core`, `assemble_unit`, `package_unit`) when the acceptance rule or tool description implies dependencies on prior outputs.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Required input dependencies for the target processing step (e.g., `output:form_core` for `assemble_unit`)  
- Starting stock status (whether prior processing has been performed)  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: verifying inputs | provides: validated prerequisites]  
2. If validation confirms prerequisites are met:  
   - Proceed with the target processing step.  
3. If validation identifies missing prerequisites:  
   - Execute the necessary prerequisite processing steps (e.g., `form_core` before `assemble_unit`).  
   - Reinspect to confirm prerequisites are now satisfied.  

## Verification  
- Confirm that all required inputs for the target step are explicitly listed in `available_outputs` after inspection.  
- Ensure no processing steps have been repeated, as this would irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not execute a processing step if its required inputs are not explicitly present in `available_outputs`.  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before any processing step that depends on prior outputs (e.g., `assemble_unit` requires `form_core`).  

## Output  
A confirmed state where all prerequisites for the target processing step are met, enabling safe execution without irreversible failure.
