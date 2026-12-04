---
name: dependency-w11-r18
description: |
  Provisional Skill: **Product-orion Assembly Requirements**
---

### Provisional Skill: **Product-orion Assembly Requirements**

**Established Rules from Observations:**  
- The `finish_work_order` submission failed despite completing `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, and `calibrate_bench`.  
- The terminal state indicates **3/4 required outputs** were completed, implying one critical output (e.g., `package_unit` or `tune_unit`) was missing.  
- The `treat_core` was present in starting_stock but not explicitly used in the steps, suggesting it may be a prerequisite for another unexecuted step.  

**Untested Possibilities:**  
- The missing output could be `package_unit` (not executed in the trajectory) or `tune_unit` (untested).  
- Reordering steps (e.g., calibrating the bench earlier) might not affect outcome but was not validated.  

**Evidence-Ruled-Out Cases:**  
- Completing only **five steps** (as done here) is insufficient for product-orion acceptance.  
- The `treat_core` alone (from starting_stock) does not satisfy the product’s acceptance rule.  

**Unresolved Cases:**  
- Which specific output(s) are required beyond the five completed steps?  
- Is `treat_core` a required input for another step (e.g., `package_unit`)?  

## Purpose  
Ensure all required outputs for product-orion acceptance are explicitly completed before submission, avoiding irreversible failures from missing dependencies.

## When to Use  
Before executing `finish_work_order` or any step that generates a required output for product-orion acceptance (e.g., `package_unit`, `tune_unit`).

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Product-orion acceptance rule (explicit list of required outputs)  
- Starting stock status (whether prior processing has been performed)  

## Workflow  
1. Use `inspect` to read `available_outputs` and confirm the current state of the workpiece.  
2. [reuse skill: validate-processing-prerequisites | when: pre-submission validation | provides: prerequisite confirmation]  
   - Cross-reference required outputs in the product-orion acceptance rule against `available_outputs`.  
   - Execute missing prerequisite steps (e.g., `package_unit`, `tune_unit`) if any required outputs are unconfirmed.  
3. Reinspect to confirm all required outputs are explicitly present in `available_outputs`.  
4. Proceed with `finish_work_order` only if all required outputs are confirmed.  

## Verification  
- Confirm all outputs in the product-orion acceptance rule are explicitly listed in `available_outputs` after validation.  
- Ensure no processing steps have been repeated, as this would irreversibly scrap the workpiece.  

## Constraints / Guardrails  
- Do not submit via `finish_work_order` unless all required outputs are explicitly confirmed in `available_outputs`.  
- Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will scrap the workpiece and end the order.  
- Prerequisite validation must occur before submission, even if prior steps were completed.  

## Output  
A confirmed state where all required outputs for product-orion acceptance are explicitly present in `available_outputs`, enabling safe submission without irreversible failure.
