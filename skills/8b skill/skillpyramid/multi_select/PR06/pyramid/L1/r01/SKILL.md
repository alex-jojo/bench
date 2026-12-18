---
name: supplier-always-checks
description: |
  Verifies mandatory entity identity and account ownership checks for all supplier applications
---

# Supplier Always Checks

## Purpose
Perform non-conditional entity verification and ownership checks required for all supplier applications.

## When to Use
- As the first step in every supplier application review
- Before evaluating any conditional checks (C-F)

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
2. If Check A fails:
   - Flag as defective with "request_changes"
   - Continue inspecting other checks
3. If Check A passes:
   - Proceed to account ownership verification (Check B)
   - [reuse skill: account-ownership-verification | when: after A | provides: ownership check]
   - If Check B fails:
     - Flag as defective with "request_changes"
     - Continue inspecting other checks
   - If both checks pass:
     - Proceed to conditional checks (C-F)

## Verification
- Confirm Check A: applicant_name matches credential_name
- Confirm Check B: applicant_entity_id matches account_owner_entity_id
- Both checks must complete successfully for approval

## Constraints / Guardrails
- No attribute dependencies
- Must be inspected before any other checks
- Cannot be skipped or conditional

## Output
- Findings from Check A and Check B
- "request_changes" if either check has a defect
- "approve" only when all checks pass
