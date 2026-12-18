---
name: always-applicable-checks
description: |
  Reusable skill for mandatory checks A and B in all supplier applications
---

# Always Applicable Checks

## Purpose
Verify entity identity and account ownership for all supplier applications, regardless of other attributes.

## When to Use
- For every supplier application review
- Before inspecting any other checks

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)
- Applicant entity ID (applicant_entity_id)
- Account owner entity ID (account_owner_entity_id)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
2. [reuse skill: check-b-account-ownership | when: always | provides: ownership verification]
3. Confirm both checks are consistent with findings

## Verification
- Check A: Confirm applicant_name matches credential_name
- Check B: Confirm applicant_entity_id matches account_owner_entity_id
- Both checks must pass for approval

## Constraints / Guardrails
- No attribute dependencies
- Must be inspected before any other checks
- Cannot be skipped or conditional

## Output
- Findings from Check A and Check B
- "approve" if both checks are consistent
- "request_changes" if either check has a defect
