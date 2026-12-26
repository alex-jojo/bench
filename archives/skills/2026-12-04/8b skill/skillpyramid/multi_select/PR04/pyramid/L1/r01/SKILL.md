---
name: check-entity-identity
description: |
  Verify applicant's name matches credential for entity identity
---

# Check Entity Identity

## Purpose
Confirm the applicant's name matches the credential name to verify entity identity.

## When to Use
Always required. [reuse skill: check-entity-identity | when: entity verification | provides: entity name match]

## Inputs / Expected Context
- Applicant's name from application
- Credential name from verification records

## Workflow
1. Compare applicant's name with credential name
2. Verify match through inspection
3. Record finding and evidence ID from inspection

## Verification
Check if finding indicates "consistent" match between applicant and credential names.

## Constraints / Guardrails
- Must be inspected for all applications
- No attribute dependencies (always required)
- Defective material does not affect applicability

## Output
Evidence ID from successful inspection of entity identity verification
