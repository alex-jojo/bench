---
name: dependency-w11-r20
description: |
  Provisional Skill: **Direct Submission When Target Output is Present in Starting Stock** with prerequisite validation
---

# Validate Prerequisites Before Direct Submission

## Purpose  
Confirm the target output is explicitly present in starting_stock and validate no prerequisites require processing steps before submitting directly.

## When to Use  
When the target output is explicitly listed in starting_stock and no processing steps are required, but prerequisite validation must be confirmed first.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Target output explicitly present in starting_stock (e.g., `output:treat_core`)  
- No derived dependencies requiring prior processing steps  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: confirming prerequisites | provides: prerequisite validation]  
2. Use `inspect` to read `available_outputs` and confirm the target output is present in starting_stock.  
3. If validation confirms no required inputs are missing for the target output:  
   - Submit directly using `finish_work_order` without processing steps.  
4. Avoid reprocessing or modifying outputs that are already fulfilled.  

## Verification  
- Confirm the reuse reference to `validate-processing-prerequisites` was executed.  
- Ensure `inspect` confirms the target output is present in starting_stock.  
- Verify no processing steps were executed unnecessarily.  

## Constraints / Guardrails  
- Do not execute processing steps if the target output is explicitly present in starting_stock.  
- Repeating completed operations (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece.  
- Prerequisite validation must occur before submission, even when the target is already present.  

## Output  
A confirmed state where the target output is present in starting_stock, prerequisites are validated, and the workpiece was submitted directly without processing.
