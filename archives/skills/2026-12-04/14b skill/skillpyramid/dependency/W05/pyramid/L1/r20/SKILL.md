---
name: dependency-w05-r20
description: |
  Validate packaging prerequisites for delivery
---

# Packaging Prerequisite Validation for Delivery

## Purpose  
Ensure packaging requirements are explicitly validated before delivery attempts to prevent rejection due to missing outputs like `package_unit`.

## When to Use  
Before executing the `deliver` action, particularly when `package_unit` is explicitly required by acceptance rules but not confirmed as completed.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Acceptance rules for delivery  
- Evidence of prior completion of `assemble_unit`, `calibrate_bench`, and `tune_unit`  

## Workflow  
1. **Inspect** the workpiece to confirm availability of all required delivery prerequisites.  
2. **Reuse** [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations] to verify if `package_unit` (or equivalent) is required and available.  
3. **Proceed** with `deliver` only if validation confirms all delivery prerequisites are satisfied.  

## Verification  
- Confirm `inspect` reports no missing processing prerequisites for delivery.  
- Ensure `package_unit` is explicitly listed in `available_outputs` if required by acceptance rules.  
- Verify `deliver` is only attempted after successful validation.  

## Constraints / Guardrails  
- Cannot bypass validation; skipping guarantees delivery rejection.  
- Assumes acceptance rules may require `package_unit` unless explicitly confirmed otherwise.  

## Output  
- Confirmed availability of all delivery prerequisites, including packaging requirements if applicable.
