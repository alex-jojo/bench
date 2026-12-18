---
name: always-required-checks
description: |
  Verifies mandatory entity identity and account ownership for all supplier applications
---

# Always Required Checks (A and B)

## Purpose
Perform mandatory entity verification checks (A and B) that apply to all supplier applications regardless of attributes.

## When to Use
- For any supplier application
- As the first step in the review process
- When entity-level validation is required

## Inputs / Expected Context
- Applicant name and credential name
- Applicant entity ID and account owner entity ID
- Application ID for inspection calls

## Workflow
1. **Entity Identity Verification (Check A)**  
   [reuse skill: always-required-checks | when: entity identity verification | provides: name consistency check]  
   - Validate applicant name matches credential name  
   - Execute `inspect(application_id, "A")` to confirm consistency  

2. **Account Ownership Verification (Check B)**  
   [reuse skill: always-required-checks | when: account ownership validation | provides: ID alignment check]  
   - Confirm applicant entity ID matches account owner entity ID  
   - Execute `inspect(application_id, "B")` to validate alignment  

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
```

```text
name: multi-select-pr07-r02
description: Provisional Skill: Supplier Application Review Rules

# Supplier Application Review Rules

## Purpose
Evaluate supplier applications using predefined checks based on application attributes.

## When to Use
- For reviewing supplier applications
- When determining approval or requiring changes
- For applications with known attribute patterns

## Inputs / Expected Context
- Application ID
- Settlement region/channel
- Data access level
- Onsite service status
- Supplier tier
- Entity name/ID pairs

## Workflow
1. **Mandatory Checks**  
   [reuse skill: always-required-checks | when: entity verification | provides: A and B]  
   - Execute checks A and B for all applications  

2. **Conditional Checks**  
   - **Check C (Direct Settlement Documents):**  
     - Required if `settlement_channel` is `direct`  
     - Use `inspect(application_id, "C")` for document validation  

   - **Check D (Platform Payment Authorization):**  
     - Required if `settlement_channel` is `platform`  
     - Use `inspect(application_id, "D")` for authorization verification  

   - **Check E (Data Processing Terms):**  
     - Required if `data_access` is `anonymous` or `personal`  
     - Use `inspect(application_id, "E")` for terms validation  

   - **Check F (Onsite Staff Credentials):**  
     - Required if `onsite_service` is `true`  
     - Use `inspect(application_id, "F")` for credential verification  

3. **Decision Making**  
   - If all applicable checks pass: `approve`  
   - If any check fails: `request_changes`  

## Verification
- Confirm all applicable checks are executed based on attributes  
- Validate findings against evidence IDs from inspect calls  

## Constraints / Guardrails
- **Attribute-Driven:** Checks C-F depend on specific attributes  
- **Order-Dependent:** Mandatory checks must precede conditional checks  
- **No Attribute Conflicts:** Ensures consistent evaluation logic  

## Output
- `check_id`: All applicable checks (A-F)  
- `finding`: "pass" or "fail" for each check  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
