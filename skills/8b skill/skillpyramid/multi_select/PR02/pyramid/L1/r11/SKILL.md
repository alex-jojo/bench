---
name: supplier-check-applicability-rules
description: |
  Determines check applicability for supplier applications using attribute-based conditions
---

# Supplier Check Applicability Rules

## Purpose
Evaluate which checks are applicable for a supplier application based on predefined attribute conditions.

## When to Use
When reviewing a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: evaluating attribute combinations | provides: check applicability conditions]

1. **Check B (Account Ownership)**  
   - Applicable when `supplier_tier == "premium"`  

2. **Check D (Platform Payment Authorization)**  
   - Applicable when `settlement_channel == "platform"`  

3. **Check C (Direct Settlement Documents)**  
   - Inapplicable when `settlement_channel == "platform"`  

4. **Check F (Onsite Staff Credentials)**  
   - Applicable when `onsite_service == "true"` and `supplier_tier == "premium"`  

5. **Check E (Data Processing Terms)**  
   - Applicable when `data_access == "personal"`  

6. **Check A (Entity Identity)**  
   - Always applicable  

## Verification
- Confirm all checks are evaluated against their defined attribute conditions.
- Validate that each check depends on at most two attributes.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.
- **Always evaluate** checks with unconditional applicability (e.g., Check A).
- **Must be used as a lower-level atomic skill** by higher-level policies.

## Output
- Applicability conditions for each check based on attribute combinations.
- Boolean result for each check's applicability.
