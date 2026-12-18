---
name: determine-check-applicability
description: |
  Evaluates check applicability based on attribute combinations using predefined conditions
---

# Determine Check Applicability

## Purpose
Evaluate which checks are applicable for a supplier application based on attribute combinations.

## When to Use
When assessing a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
[reuse skill: attribute-based-check-conditions | when: attribute combinations | provides: check applicability conditions]

1. **Evaluate Applicability Conditions:**  
   - Use the results from `attribute-based-check-conditions` to determine applicability.  
   - For example:  
     - If `onsite_service == "true"` and `supplier_tier == "premium"`, Check F is applicable.  
     - If `supplier_tier == "premium"`, Check B is applicable.  
     - If `data_access == "personal"`, Check E is applicable.  

2. **Trigger Inspections:**  
   - Inspect checks with applicable conditions using `inspect(application_id, check_id)`.  
   - Always inspect checks with unconditional applicability (e.g., Check A).  

3. **Track Applicability:**  
   - Record which checks are applicable based on attribute combinations.  
   - If attributes are incomplete, defer to policy rules for resolution.  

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
