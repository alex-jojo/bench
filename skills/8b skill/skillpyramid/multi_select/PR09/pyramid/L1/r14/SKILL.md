---
name: check-entity-identity-account-ownership
description: |
  Verifies applicant identity and account ownership through mandatory checks
---

# Entity Identity and Account Ownership Verification

## Purpose
Confirms the applicant's entity identity matches credentials and validates account ownership through entity ID comparison.

## When to Use
Always required for all supplier applications, regardless of attributes.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: always | provides: entity and account verification]
2. Proceed to other checks as needed

## Verification
Confirm both checks are applied and findings are consistent with evidence.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies
- Must be completed before other checks

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
