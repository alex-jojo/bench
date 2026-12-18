---
name: multi-select-pr07-r06
description: |
  Supplier Application Check Applicability Rules with Reused Entity Verification
---

# Supplier Application Check Applicability Rules

## Purpose
Determine which checks to apply based on application attributes while reusing mandatory entity verification checks.

## When to Use
- For any supplier application
- When evaluating check applicability based on attributes
- After verifying entity identity and account ownership

## Inputs / Expected Context
- Application attributes: supplier_tier, settlement_channel, data_access, onsite_service
- Applicant name, credential name, entity ID, account owner entity ID

## Workflow
1. [reuse skill: always-required-checks | when: entity verification required | provides: mandatory identity/ownership checks]
2. **Check C (Direct settlement documents)**  
   - Inspect if `settlement_channel == "direct"`  
   - Use `inspect(application_id, "C")` to verify document details  
3. **Conditional Checks (D, E, F)**  
   - Inspect based on remaining attributes:  
     - Check D: `data_access != "none"`  
     - Check E: `onsite_service == true`  
     - Check F: `settlement_region == "overseas"`  
4. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.

## Verification
- Confirm mandatory checks (A/B) are always executed  
- Validate conditional checks against remaining attributes  
- Ensure no attribute dependency for mandatory checks  

## Constraints / Guardrails
- **Mandatory Reuse**: Always execute A/B before conditional checks  
- **Attribute Independence**: A/B are not tied to supplier_tier  
- **Order Dependency**: A/B must precede conditional checks  

## Output
- `check_id`: "A", "B", "C", "D", "E", or "F"  
- `finding`: "pass" or "fail"  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
