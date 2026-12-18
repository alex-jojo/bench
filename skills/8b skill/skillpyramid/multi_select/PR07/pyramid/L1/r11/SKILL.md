---
name: always-required-checks
description: |
  Verifies mandatory entity identity and account ownership for all supplier applications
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
```

```text
name: multi-select-pr07-r11
description: Provisional Skill: Supplier Application Review Rules

# Provisional Skill: Supplier Application Review Rules

[reuse skill: always-required-checks | when: always required | provides: entity and account verification]

## Purpose
Evaluate supplier applications by inspecting required checks and conditional validations

## When to Use
- For supplier application reviews
- When entity verification is mandatory
- For conditional checks based on application attributes

## Inputs / Expected Context
- Application ID
- Supplier attributes: settlement_region, settlement_channel, data_access, onsite_service, supplier_tier
- Credential information
- Account owner details

## Workflow
1. **Mandatory Checks**  
   [reuse skill: always-required-checks | when: always required | provides: entity and account verification]  
   - Execute Check A (Entity Identity) and Check B (Account Ownership)  
   - Use `inspect(application_id, "A")` and `inspect(application_id, "B")`  

2. **Conditional Checks**  
   - **Check C (Direct Settlement Documents)**  
     - Required only if `settlement_channel` is **direct**  
     - Use `inspect(application_id, "C")` when applicable  

   - **Check D (Platform Payment Authorization)**  
     - Required when `settlement_channel` is **platform**  
     - Use `inspect(application_id, "D")` when applicable  

   - **Check E (Data Processing Terms)**  
     - Required if `data_access` is **personal** or `supplier_tier` is **premium**  
     - Use `inspect(application_id, "E")` when applicable  

   - **Check F (Onsite Staff Credentials)**  
     - Required when `onsite_service` is **true**  
     - Use `inspect(application_id, "F")` when applicable  

3. **Decision Making**  
   - If any mandatory check fails: `request_changes`  
   - If all checks pass: `approve`  

## Verification
- Confirm mandatory checks are always executed  
- Validate conditional checks based on attribute values  
- Ensure proper error handling for defective findings  

## Constraints / Guardrails
- **Mandatory Checks**: Always executed first  
- **Conditional Checks**: Dependent on at most two attributes  
- **Order**: Mandatory checks must precede conditional checks  

## Output
- `check_id`: All applicable checks (A, B, C, D, E, F)  
- `finding`: "pass" or "fail" for each check  
- `evidence_id`: From inspect calls  
- `decision`: "approve" or "request_changes"
