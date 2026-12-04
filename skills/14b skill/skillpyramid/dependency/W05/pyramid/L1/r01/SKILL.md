---
name: dependency-w05-r01
description: |
  Treated Core Production with Prerequisite Validation via Reuse
---

# Treated Core Production with Prerequisite Validation

## Purpose  
Produce `output:treat_core` by delegating prerequisite validation to the shared `core-formation-prerequisite-validation` skill and executing the core operation if validation succeeds.

## When to Use  
When the target is `output:treat_core` and prerequisite validation is required before processing.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Target operation: `treat_core`  
- Acceptance rules for `output:treat_core`  

## Workflow  
1. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
2. **Inspect** to confirm `output:treat_core` is available post-validation.  
3. **Submit** via `finish_work_order` if validation passes and output is confirmed.  

## Verification  
- Confirm the reuse step [reuse skill: core-formation-prerequisite-validation] completed without errors.  
- Ensure `output:treat_core` is explicitly listed in `available_outputs` via `inspect`.  
- Ensure no `missing_processing_prerequisite` errors occur during `treat_core`.  

## Constraints / Guardrails  
- The reuse step must complete successfully before proceeding to `treat_core`.  
- Cannot bypass validation; skipping guarantees failure for dependent operations.  

## Output  
- `output:treat_core` produced after successful validation and inspection.
