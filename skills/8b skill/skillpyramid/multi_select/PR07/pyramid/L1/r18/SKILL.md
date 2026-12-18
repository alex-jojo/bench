---
name: multi-select-pr07-r18
description: |
  Provisional Skill: Supplier Application Check Applicability Rules with Shared Checks
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks are applicable for supplier applications based on attribute values, using shared mandatory checks for entity verification.

## When to Use
- For any supplier application review
- After verifying always-required checks (A and B)
- When evaluating conditional checks (C-F) based on attributes

## Inputs / Expected Context
- Application ID
- Supplier attributes: supplier_tier, settlement_region, settlement_channel, data_access, onsite_service

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: mandatory checks A and B]
2. **Check C (Direct settlement documents)**  
   - Inapplicable when `settlement_channel == "platform"`  
   - Use `inspect(application_id, "C")` to verify document number and validity  

3. **Check D (Platform payment authorization)**  
   - Applicable when `settlement_channel == "platform"`  
   - Use `inspect(application_id, "D")` to validate authorizing entity and signature  

4. **Check E (Data processing terms)**  
   - Applicable when `data_access == "anonymous"`  
   - Use `inspect(application_id, "E")` to confirm purpose limitations and deletion terms  

5. **Check F (Onsite staff credentials)**  
   - Applicable when `onsite_service == true`  
   - Use `inspect(application_id, "F")` to verify staff credentials and validity  

6. **Decision Making**  
   - If any applicable check has a defective finding: `request_changes`  
   - Otherwise: `approve`  

## Verification
- Confirm mandatory checks (A and B) are always executed  
- Validate conditional checks (C-F) based on attribute values  
- Ensure no attribute dependency for mandatory checks  

## Constraints / Guardrails
- **Mandatory**: Always-required checks (A and B) must be completed first  
- **Attribute-Driven**: Conditional checks (C-F) depend on specific attributes  
- **No Overlap**: Shared checks (A and B) are not re-evaluated in this skill  

## Output
- `check_id`: "C", "D", "E", or "F" (based on attribute values)  
- `finding`: "valid" or "defective"  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
