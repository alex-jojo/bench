---
name: check-a-entity-identity
description: |
  Verify applicant's name matches entity credential name
---

# Check A: Entity Identity

## Purpose
Verify the applicant's name matches the entity credential name to ensure identity consistency.

## When to Use
Always required for all supplier applications, regardless of attribute values.

## Inputs / Expected Context
- Applicant's name from the application
- Credential name from the entity verification record

## Workflow
[reuse skill: check-a-entity-identity | when: Always required | provides: Entity identity verification]
1. Compare the applicant's name with the credential name
2. If they match, record "consistent" finding
3. If they don't match, record "mismatch" finding
4. Always apply this check before evaluating other checks

## Verification
Confirm the applicant's name matches the credential name in the entity verification record.

## Constraints / Guardrails
- Must be applied unconditionally for all applications
- No attribute dependencies (supplier_tier, settlement_region, etc.)
- Cannot be skipped or conditional

## Output
Evidence of name match or mismatch between applicant and credential
