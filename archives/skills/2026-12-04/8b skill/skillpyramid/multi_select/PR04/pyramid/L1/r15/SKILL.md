---
name: check-entity-identity
description: |
  Verify applicant's name matches credential for entity identity
---

# Check Entity Identity

## Purpose
Confirm the applicant's name matches the credential name to verify entity identity.

## When to Use
[reuse skill: check-entity-identity | when: always required | provides: entity identity verification]
Always required, regardless of supplier tier or other attributes.

## Inputs / Expected Context
- Applicant's name from application
- Credential name from verification records

## Workflow
1. Compare applicant's name with credential name
2. [reuse skill: check-entity-identity | when: name verification | provides: entity match confirmation]
3. Verify match through inspection
4. Record finding and evidence ID from inspection

## Verification
Check if finding indicates "consistent" match between applicant and credential names.

## Constraints / Guardrails
- Must be inspected for all applications
- No attribute dependencies (always required)
- Defective material does not affect applicability

## Output
Evidence ID from successful inspection of entity identity verification
