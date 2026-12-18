---
name: multi-select-pr07-r17
description: |
  Supplier Application Check Applicability Rules with Reused Mandatory Checks
---

# Supplier Application Check Applicability Rules (R17)

## Purpose
Determine applicable checks for supplier applications based on observed attributes, delegating mandatory checks to a reusable skill.

## When to Use
- When evaluating check applicability for supplier applications
- After verifying always-required checks (A and B)
- For conditional checks based on attributes like settlement_channel and data_access

## Inputs / Expected Context
- Application ID
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)
- `settlement_region` (domestic/overseas)

## Workflow
1. [reuse skill: always-required-checks | when: mandatory entity verification | provides: entity identity and account ownership checks]
2. **Check D (Platform Payment Authorization)**  
   - Inspect if `settlement_channel == "platform"`  
   - Use `inspect(application_id, "D")`  
3. **Check E (Data Processing Terms)**  
   - Inspect if `data_access == "anonymous"`  
   - Use `inspect(application_id, "E")`  
4. **Check F (Onsite Staff Credentials)**  
   - Inspect if `onsite_service == true`  
   - Use `inspect(application_id, "F")`  
5. **Decision Making**  
   - If all inspected checks pass: `approve`  
   - If any check fails: `request_changes`  

## Verification
- Confirm mandatory checks (A and B) are always executed  
- Validate conditional checks (D, E, F) based on attribute values  
- Ensure no attribute dependencies beyond specified conditions  

## Constraints / Guardrails
- **Mandatory Delegation**: Always reference always-required-checks for A and B  
- **Attribute-Specific Checks**: D, E, F depend on up to two attributes  
- **No Overlap**: Checks are independent and non-conflicting  

## Output
- `check_id`: "D", "E", "F" (and "A", "B" via reused skill)  
- `finding`: "pass" or "fail"  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
