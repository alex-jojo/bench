---
name: dependency-w11-r02
description: |
  Provisional Skill: Form Core Output Directly with Prerequisite Validation
---

# Provisional Skill: Form Core Output Directly with Prerequisite Validation

## Purpose  
Produce `output:form_core` directly when `output:treat_core` is already present in the starting stock, with explicit prerequisite validation to avoid redundant operations.

## When to Use  
When the target is to produce `output:form_core` and `output:treat_core` is confirmed in the starting stock via prerequisite validation.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Confirmation that `output:treat_core` is present in the starting stock  
- No untested dependencies requiring additional processing steps  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing form_core | provides: prerequisite validation]  
2. If `output:treat_core` is confirmed available via validation:  
   - Execute `form_core` to produce `output:form_core`  
   - Submit via `finish_work_order` to complete the work order  
3. Avoid re-executing completed operations (e.g., `form_core` if `output:form_core` already exists) to prevent scrapping the workpiece.  

## Verification  
- Confirm `output:treat_core` is explicitly listed in `available_outputs` after prerequisite validation.  
- Ensure `form_core` execution succeeds without redundant calls.  

## Constraints / Guardrails  
- Do not execute `form_core` if `output:treat_core` is not explicitly present in `available_outputs`.  
- Repeating `form_core` after successful execution will irreversibly scrap the workpiece.  

## Output  
`output:form_core` generated directly from the starting stock, with prerequisite validation ensuring safe execution.
