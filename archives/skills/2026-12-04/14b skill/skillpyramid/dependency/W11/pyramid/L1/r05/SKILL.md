---
name: dependency-w11-r05
description: |
  Assembly-Station Output Production with Prerequisite Validation
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose  
Produce the `output:assemble_unit` by validating prerequisites and executing the assembly operation after confirming dependencies are satisfied.

## When to Use  
When the starting stock lacks `output:form_core` but includes `output:treat_core`, and `assemble_unit` is required to produce the target output.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Starting stock containing `output:treat_core` but not `output:form_core`  
- Target requirement to produce `output:assemble_unit`  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before `assemble_unit` | provides: confirmed prerequisites for `assemble_unit` execution]  
2. Execute `assemble_unit` after validation confirms all required inputs (e.g., `output:form_core`) are available.  
3. Use `finish_work_order` to submit the target once `assemble_unit` is completed.  

## Verification  
- Confirm `output:assemble_unit` is present in `available_outputs` after execution.  
- Ensure no redundant operations were executed (e.g., `form_core` was not repeated).  

## Constraints / Guardrails  
- Do not execute `assemble_unit` without first validating prerequisites via `validate-processing-prerequisites`.  
- Repeating completed operations (e.g., `form_core`) will irreversibly scrap the workpiece.  

## Output  
The `output:assemble_unit` produced after validating and satisfying all prerequisite dependencies.
