---
name: multi-select-pr07-r20
description: |
  Supplier Application Check Applicability Rules with Shared Entity Checks
---

## Purpose
Determine applicable checks for supplier applications using shared entity verification and attribute-based conditional checks.

## When to Use
- For any supplier application review
- After verifying mandatory entity checks (A and B)
- When evaluating conditional checks based on attributes

## Inputs / Expected Context
- Application ID
- Applicant name and credential name
- Applicant entity ID and account owner entity ID
- Settlement region/channel
- Data access level
- Onsite service status

## Workflow
1. [reuse skill: always-required-checks | when: entity verification | provides: identity and ownership validation]
2. **Check D (Platform Payment Authorization)**  
   - Applicable if `settlement_channel` is `platform`  
   - Use `inspect(application_id, "D")` to verify platform authorization  
3. **Check E (Data Processing Terms)**  
   - Applicable if `data_access` is `anonymous`  
   - Use `inspect(application_id, "E")` to confirm data terms  
4. **Conditional Checks**:  
   - If `settlement_channel` is `direct`: Inspect Check C  
   - If `onsite_service` is `true`: Inspect Check F  
5. **Decision Making**  
   - If all applicable checks pass: `approve`  
   - If any check fails: `request_changes`

## Verification
- Confirm entity checks (A/B) are delegated to shared skill  
- Validate conditional checks match attribute values  
- Ensure no duplicate logic for mandatory checks

## Constraints / Guardrails
- **Mandatory Delegation**: Always use shared checks A/B  
- **Attribute Dependency**: Conditional checks (C/D/E/F) depend on at most two attributes  
- **Order Dependency**: Entity checks must precede conditional evaluations  

## Output
- `check_id`: "A", "B", and conditional checks as applicable  
- `finding`: From inspect calls  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
