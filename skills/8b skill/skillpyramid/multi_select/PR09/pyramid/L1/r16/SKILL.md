---
name: check-entity-identity-account-ownership
description: |
  Verifies entity identity and ownership by reusing lower-level verification skill
---

# Check Entity Identity and Account Ownership

## Purpose
Verify applicant entity identity and account ownership using a reusable lower-level verification skill.

## When to Use
Always required for all supplier applications as a mandatory prerequisite. Must be completed before other checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification | provides: identity confirmation]
2. [reuse skill: verify-entity-identity-ownership | when: account ownership | provides: entity ID validation]
3. Collect findings and evidence IDs from the verification skill
4. Return results for mandatory entity verification

## Verification
Confirm the verification skill's findings are applied and consistent with evidence. Ensure no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- Depends on lower-level verification skill
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings from the entity verification process
