---
name: multi-select-pr10-r10
description: |
  Supplier Application Review Rules with Reuse of Direct Settlement Check
---

# Supplier Application Review Rules with Reuse

## Purpose
Applies review checks based on supplier attributes, reusing the direct settlement document verification skill when applicable.

## When to Use
- When reviewing supplier applications with attributes that determine check applicability.

## Inputs / Expected Context
- `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` attributes
- Application ID for inspections

## Workflow
1. **Determine Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select Applicable Checks**:  
   - [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C]  
   - Apply **D** if `settlement_channel == "platform"`.  
   - Apply **E** if `data_access == "personal"`.  
   - Apply **F** if `onsite_service == true`.  
   - Apply **B** if `supplier_tier == "premium"`.  
   - **Check A** is untested; include only if further evidence confirms its dependency.  
3. **Submit Report**: Include findings and evidence IDs for all applicable checks. Use `request_changes` if any findings are defective.  

## Verification
- Confirm all applicable checks are executed based on attribute values.
- Validate that Check C is properly delegated to the reusable skill.

## Constraints / Guardrails
- Only apply checks when their conditions are met.
- Requires valid application ID for inspections.
- Does not handle unobserved attributes or edge cases beyond defined rules.

## Output
- Report with findings, evidence IDs, and decision (approve/request_changes).
