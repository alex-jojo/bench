---
name: multi-select-pr02-r12
description: |
  Supplier Application Review Rules with Attribute-Based Applicability
---

## Purpose
Evaluate supplier applications using attribute-based check applicability rules defined in a shared skill.

## When to Use
When reviewing supplier applications with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Reuse of attribute-based-check-conditions for attribute-dependent check applicability

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Check A (Entity Identity)**  
   - Always applicable  
   - Evidence: Inspected in step 1 with reward 1 regardless of attributes  

2. **Check B (Account Ownership)**  
   - Applicable when `supplier_tier == "premium"`  
   - Evidence: Inspected in step 2 with reward 1 for `supplier_tier: premium`  

3. **Check D (Platform Payment Authorization)**  
   - Applicable when `settlement_channel == "platform"`  
   - Evidence: Inspected in step 3 with reward 1 for `settlement_channel: platform`  

## Verification
- Confirm all applicable checks are inspected and reported via shared conditions.  
- Validate findings against attribute-dependent rules from attribute-based-check-conditions.

## Constraints / Guardrails
- Always inspect checks with unconditional applicability (e.g., Check A).  
- Complete all checks even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
