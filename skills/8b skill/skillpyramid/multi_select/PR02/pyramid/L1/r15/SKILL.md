---
name: check-applicability-rules
description: |
  Determine applicable checks based on supplier application attributes using shared conditions
---

# Check Applicability Rules

## Purpose
Identify which checks to apply based on attribute combinations for supplier applications by reusing shared condition logic.

## When to Use
When evaluating a supplier application with attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier.

## Inputs / Expected Context
- Application attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Check ID to evaluate applicability for

## Workflow
1. **Check F (Onsite Staff Credentials)**  
   [reuse skill: attribute-based-check-conditions | when: evaluating check F | provides: onsite_service and supplier_tier conditions]  
   - Applicable when `onsite_service == "true"` and `supplier_tier == "premium"`  

2. **Check B (Account Ownership)**  
   [reuse skill: attribute-based-check-conditions | when: evaluating check B | provides: supplier_tier condition]  
   - Applicable when `supplier_tier == "premium"`  

3. **Check E (Data Processing Terms)**  
   [reuse skill: attribute-based-check-conditions | when: evaluating check E | provides: data_access condition]  
   - Applicable when `data_access == "personal"`  

4. **Check C (Direct Settlement Documents)**  
   [reuse skill: attribute-based-check-conditions | when: evaluating check C | provides: settlement_channel condition]  
   - Applicable when `settlement_channel == "direct"`  

5. **Check D (Platform Payment Authorization)**  
   [reuse skill: attribute-based-check-conditions | when: evaluating check D | provides: settlement_channel condition]  
   - Applicable when `settlement_channel == "platform"`  

6. **Check A (Entity Identity)**  
   - Always applicable  
   - Evidence: Inspected in step 1 with reward 1 regardless of attributes  

## Verification
- Confirm all checks are evaluated against shared attribute conditions.  
- Validate findings against the reused condition logic.

## Constraints / Guardrails
- Each check depends on **at most two attributes**.  
- **Always inspect** checks with unconditional applicability (e.g., Check A).  
- **Complete all checks** even if defects are found.

## Output
- Report with applicable checks, findings, evidence IDs, and decision (`approve` or `request_changes`).
