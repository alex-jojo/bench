---
name: multi-select-pr10-r20
description: |
  Supplier Application Review Rules with Check C Reuse
---

# Supplier Application Review Rules with Check C Reuse

## Purpose
Applies review rules to supplier applications, including direct settlement document verification when applicable.

## When to Use
- When reviewing supplier applications with potential direct settlement requirements.

## Inputs / Expected Context
- `settlement_channel` attribute value
- `onsite_service` attribute value
- Application ID for inspection
- `supplier_tier` attribute value (standard/premium)

## Workflow
1. **Check Onsite Service (F)**: If `onsite_service` is `true`, inspect [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C].  
2. **Check Entity Identity (A)**: Always inspect entity identity verification.  
3. **Check Account Ownership (B)**: Always inspect account ownership validation.  
4. **Check Direct Settlement Documents (C)**: If `settlement_channel == "direct"`, inspect [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: Check C].  
5. **Check Platform Authorization (D)**: If `settlement_channel == "platform"`, inspect platform payment authorization.  
6. **Check Data Processing Terms (E)**: If `data_access == "personal"` or `data_access == "anonymous"`, inspect data processing terms.  
7. **Submit Decision**: Approve if all applicable checks pass; request changes if any findings are defective.

## Verification
- Confirm onsite service checks when `onsite_service` is `true`.  
- Validate direct settlement documents when `settlement_channel == "direct"`.  
- Ensure data processing terms are inspected for non-none data access.  
- Verify all required checks are executed based on attribute conditions.

## Constraints / Guardrails
- Only inspect checks based on attribute conditions (e.g., `settlement_channel`, `onsite_service`, `data_access`).  
- Cannot infer attribute values; must rely on provided application data.  
- Does not handle platform-specific checks unless explicitly triggered.  
- Requires valid application ID for all inspections.

## Output
- List of inspected checks with findings and evidence IDs.  
- Final decision: `approve` or `request_changes` based on check results.
