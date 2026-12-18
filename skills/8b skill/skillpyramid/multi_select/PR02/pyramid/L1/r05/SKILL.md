---
name: check-applicability-conditions
description: |
  Defines attribute-based conditions for determining check applicability in supplier applications
---

# Check Applicability Conditions

## Purpose
Establish the specific attribute combinations that determine when each check is applicable for supplier applications.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Check F (Onsite Staff Credentials)**  
   - Applicable when `onsite_service == "true"` and `supplier_tier == "premium"`  

2. **Check B (Account Ownership)**  
   - Applicable when `supplier_tier == "premium"`  

3. **Check E (Data Processing Terms)**  
   - Applicable when `data_access == "personal"`  

4. **Check C (Direct Settlement Documents)**  
   - Applicable when `settlement_channel == "direct"`  

5. **Check D (Platform Payment Authorization)**  
   - Applicable when `settlement_channel == "platform"`  

6. **Check A (Entity Identity)**  
   - Always applicable  

## Verification
- Confirm all checks are evaluated against their defined attribute conditions.
- Validate that each check depends on at most two attributes.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.
- **Must be used as a lower-level atomic skill** by higher-level policies.
- **Always evaluate** checks with unconditional applicability (e.g., Check A).

## Output
- Applicability conditions for each check based on attribute combinations.
- Boolean result for each check's applicability.
