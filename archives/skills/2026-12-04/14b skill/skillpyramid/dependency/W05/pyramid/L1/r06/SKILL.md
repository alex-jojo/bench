---
name: dependency-w05-r06
description: |
  Product-Vela Assembly Requirements with Prerequisite Validation
---

# Product-Vela Assembly Requirements with Prerequisite Validation

## Purpose  
Ensure product-vela assembly prerequisites are validated and executed in sequence for successful submission.

## When to Use  
When assembling product-vela variants requiring `output:form_core`, `output:treat_core`, and `output:calibrate_bench` in starting_stock or via execution.

## Inputs / Expected Context  
- Starting_stock containing `output:treat_core` (mandatory)  
- Available outputs from inspection (including `output:calibrate_bench`)  
- Target operation: `finish_work_order` submission  

## Workflow  
1. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
2. Execute `form_core` if validation confirms its prerequisites are met.  
3. Confirm `output:calibrate_bench` is present via inspection.  
4. Submit via `finish_work_order` only after all required outputs are available.  

## Verification  
- Confirm validation step completes without errors.  
- Ensure `output:form_core` and `output:calibrate_bench` are explicitly listed in `available_outputs` via `inspect`.  
- Ensure no `missing_processing_prerequisite` errors occur during `form_core` or submission.  

## Constraints / Guardrails  
- The prerequisite validation step must be completed before any core formation or assembly operation.  
- Cannot bypass validation; skipping guarantees failure for dependent operations.  

## Output  
- Successful submission of product-vela via `finish_work_order` with all required outputs validated and available.
