---
name: multi-select-pr02-r01
description: |
  Supplier Application Review Policy with Attribute-Based Check Applicability
---

# Supplier Application Review Policy with Attribute-Based Check Applicability

## Purpose
Evaluate supplier applications by applying attribute-based check applicability rules from a shared engine.

## When to Use
When reviewing supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

## Workflow
1. **Determine Applicable Checks**  
   [reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]  
   - Retrieve applicability conditions for all checks based on application attributes  

2. **Inspect Required Checks**  
   - Execute inspections for all applicable checks as defined in the shared conditions  
   - Collect findings and evidence IDs from successful inspections  

3. **Submit Report**  
   - Include all applicable checks with findings and evidence IDs  
   - Use `approve` if all inspected checks pass; otherwise, use `request_changes`  

## Verification
- Confirm all checks are evaluated against the shared attribute-based conditions.  
- Validate findings align with the shared applicability logic.

## Constraints / Guardrails
- Always inspect checks with unconditional applicability (e.g., Check A).  
- Complete all checks even if defects are found.  
- Delegates applicability logic to the shared skill for consistency.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
