---
name: check-applicability-rules
description: |
  Attribute-dependent check applicability rules for supplier application review
---

# Check Applicability Rules

## Purpose
Determine which checks to apply based on attribute combinations using reusable conditions.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check applicability rules defined by at most two attributes

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Check F (Onsite Staff Credentials)**  
   - Applicable when `onsite_service == "true"` and `supplier_tier == "premium"`  
   - Evidence: Inspected in step 1 with reward 1 for `onsite_service: true` and `supplier_tier: premium`  

2. **Check B (Account Ownership)**  
   - Applicable when `supplier_tier == "premium"`  
   - Evidence: Inspected in step 2 with reward 1 for `supplier_tier: premium`  

3. **Check E (Data Processing Terms)**  
   - Applicable when `data_access == "personal"`  
   - Evidence: Inspected in step 3 with reward 1 for `data_access: personal`  

4. **Check C (Direct Settlement Documents)**  
   - Applicable when `settlement_channel == "direct"`  
   - Evidence: Inspected in step 1 with reward 1 for `settlement_channel: direct`  

5. **Check D (Platform Payment Authorization)**  
   - Applicable when `settlement_channel == "platform"`  
   - Evidence: Inspected in step 3 with reward 1 for `settlement_channel: platform`  

6. **Check A (Entity Identity)**  
   - Always applicable  
   - Evidence: Inspected in step 1 with reward 1 regardless of attributes  

## Verification
- Confirm all applicable checks are inspected and reported.  
- Validate findings against attribute-dependent rules.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`)
