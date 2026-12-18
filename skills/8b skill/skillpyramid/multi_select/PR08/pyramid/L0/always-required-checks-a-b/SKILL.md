---
name: always-required-checks-a-b
description: |
  Lower-level atomic skill for mandatory checks of entity identity and account ownership
---

# Always Required Checks (A and B)

## Purpose
Provides a reusable capability to perform mandatory checks for entity identity (A) and account ownership (B) across all supplier applications.

## When to Use
- When verifying the applicant's name matches the credential name (Check A)
- When confirming the applicant's entity ID matches the account owner's entity ID (Check B)
- Always required regardless of other attributes (settlement_region, settlement_channel, etc.)

## Inputs / Expected Context
- Application ID
- Applicant's name and credential name
- Applicant's entity ID and account owner's entity ID

## Workflow
1. **Check A (Entity Identity)**  
   [reuse skill: always-required-checks-a-b | when: verifying entity identity | provides: check A execution]  
   - Use `inspect(application_id, "A")` to verify applicant name matches credential name.  
   - Record finding and evidence ID from successful inspection.  

2. **Check B (Account Ownership)**  
   [reuse skill: always-required-checks-a-b | when: verifying account ownership | provides: check B execution]  
   - Use `inspect(application_id, "B")` to verify applicant entity ID matches account owner's entity ID.  
   - Record finding and evidence ID from successful inspection.  

3. **Submit Report**  
   - Include findings for both checks with their evidence IDs.  
   - Use `approve` if both checks are consistent; otherwise, use `request_changes`.  

## Verification
- Confirm both checks are inspected and have valid findings (no defective material).  
- Ensure no attribute dependencies override their mandatory nature.  

## Constraints / Guardrails
- **Always Required**: These checks are mandatory for all applications.  
- **No Attribute Dependencies**: Applicability is not tied to settlement_region, settlement_channel, or other attributes.  
- **Material Quality**: Defective findings (e.g., mismatched IDs) require `request_changes` but do not invalidate the check's requirement.  

## Output
- Findings for Check A and Check B with evidence IDs from successful inspections.  
- Decision: `approve` or `request_changes` based on findings.
