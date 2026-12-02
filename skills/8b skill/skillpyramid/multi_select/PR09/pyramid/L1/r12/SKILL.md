---
name: supplier-application-check-a-f-reuse
description: |
  Reusable skill delegating entity identity (Check A) and onsite staff credential (Check F) validation to atomic checks
---

# Supplier Application Check A and F Reuse

## Purpose
Delegate entity identity verification (Check A) and onsite staff credential validation (Check F) to standardized atomic checks

## When to Use
- When performing supplier application reviews requiring entity verification
- When onsite staff credentials need validation for applications with onsite_service = true

## Inputs / Expected Context
- Application ID
- `onsite_service` boolean value
- `applicant_name` and `credential_name` for Check A
- Staff member's employer and credential validity for Check F

## Workflow
1. [reuse skill: check-a-and-f-identity-and-credentials | when: `onsite_service == true` or always for Check A | provides: Entity identity and onsite staff credential validation]
2. Aggregate findings from both checks
3. Return combined verification results

## Verification
- Confirm Check A findings from atomic skill evidence
- Validate Check F results based on onsite_service condition
- Ensure both checks are executed as required

## Constraints / Guardrails
- Requires proper input parameters for both checks
- Maintains dependency on `onsite_service` for Check F
- Preserves atomic skill validation constraints

## Output
- Combined findings from Check A and Check F
- Evidence IDs from atomic skill inspections
