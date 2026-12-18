---
name: check-entity-identity-account-ownership
description: |
  Verifies applicant identity and account ownership through mandatory checks by reusing foundational verification capabilities
---

# Entity Identity and Account Ownership Verification

## Purpose
Verify the applicant's identity (Check A) and account ownership (Check B) through mandatory checks by reusing foundational verification capabilities required for all supplier applications.

## When to Use
Always required for all supplier applications, regardless of attributes. Must be completed before any other checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
[reuse skill: verify-entity-identity-ownership | when: Always required for all applications | provides: Entity identity and ownership verification]
1. Collect findings and evidence IDs from the reused verification skill
2. Return results for mandatory entity verification

## Verification
Confirm the reused skill's findings are consistent with evidence. Validate that no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
