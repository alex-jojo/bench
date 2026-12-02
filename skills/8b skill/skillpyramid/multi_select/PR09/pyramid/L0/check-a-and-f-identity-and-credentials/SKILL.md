---
name: check-a-and-f-identity-and-credentials
description: |
  Validate entity identity (Check A) and onsite staff credentials (Check F) through standardized atomic checks
---

# Entity Identity and Onsite Credentials Validation

## Purpose
Perform standardized validation for entity identity (Check A) and onsite staff credentials (Check F) using atomic inspection procedures.

## When to Use
- When verifying applicant identity against credentials
- When validating staff credentials for onsite operations
- As a reusable component for supplier application reviews

## Inputs / Expected Context
- Application ID
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F
- `onsite_service` boolean value (for Check F)

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: always required for Check A | provides: entity identity verification]
2. [reuse skill: check-a-and-f-identity-and-credentials | when: onsite_service == true | provides: onsite staff credential validation]
3. Inspect Check A: Compare applicant name with credential name
4. Inspect Check F: Verify staff member's employer and credential validity
5. Return findings and evidence IDs for both checks

## Verification
- Confirm Check A findings match credential verification evidence
- Validate Check F credentials when `onsite_service == true`
- Ensure both checks are inspected per applicability rules

## Constraints / Guardrails
- Always inspect Check A regardless of attributes
- Check F depends solely on `onsite_service` value
- Must inspect both checks even if other checks fail
- Preserves original inspection procedures for each check

## Output
- Findings from Check A (entity identity) and Check F (onsite credentials)
- Evidence IDs from successful inspections
- Boolean result indicating successful validation
