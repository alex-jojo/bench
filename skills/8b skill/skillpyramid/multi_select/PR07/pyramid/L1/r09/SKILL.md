---
name: always-required-checks
description: |
  Verifies mandatory entity identity and account ownership checks (A and B) for all supplier applications
---

# Always Required Checks (A and B)

## Purpose
Verify entity identity and account ownership, which are mandatory for all supplier applications regardless of attributes.

## When to Use
- For any supplier application
- Before evaluating conditional checks (C-F)
- When entity verification is required

## Inputs / Expected Context
- Applicant name and credential name
- Applicant entity ID and account owner entity ID

## Workflow
1. **Check A (Entity Identity)**  
   - Verify applicant name matches credential name  
   - Use `inspect(application_id, "A")` to validate entity name consistency  

2. **Check B (Account Ownership)**  
   - Confirm applicant entity ID matches account owner entity ID  
   - Use `inspect(application_id, "B")` to validate entity ID alignment  

3. **Decision Making**  
   - If both checks pass: `approve`  
   - If any check fails: `request_changes`  

## Verification
- Confirm entity name and ID matches between applicant and credential  
- Ensure checks are independent of settlement_channel, data_access, etc.  

## Constraints / Guardrails
- **Mandatory**: Always executed for all applications  
- **No Attribute Dependency**: Validations are entity-based, not attribute-driven  
- **Order-Independent**: Can be performed at any stage before conditional checks  

## Output
- `check_id`: "A" and "B"  
- `finding`: "consistent" or "mismatch"  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"

[reuse skill: always-required-checks | when: entity verification required | provides: mandatory identity and ownership checks]
