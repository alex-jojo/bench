---
name: check-a-and-f-identity-and-credentials
description: |
  Atomic skill for mandatory checks A (Entity Identity) and F (Onsite Staff Credentials) with attribute-specific conditions
---

# Check A and F Atomic Validation

## Purpose
Perform mandatory checks for entity identity (always required) and onsite staff credentials (conditional on onsite_service).

## When to Use
- Always required for Check A
- Required for Check F when `onsite_service == true`

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. **Check A**: Verify applicant name matches credential (always required)
2. **Check F**: If `onsite_service == true`, validate staff credentials
3. Return findings for both checks

## Verification
- Check A: Confirm name match in inspection evidence
- Check F: Confirm credential validity when `onsite_service` is true

## Constraints / Guardrails
- Check A has no attribute dependencies
- Check F depends solely on `onsite_service` value
- Must inspect both checks even if one fails

## Output
- Findings for Check A and Check F
- Evidence IDs from inspections

[reuse skill: check-a-and-f-identity-and-credentials | when: always required | provides: entity identity verification]
[reuse skill: check-a-and-f-identity-and-credentials | when: `onsite_service == true` | provides: onsite staff verification]
