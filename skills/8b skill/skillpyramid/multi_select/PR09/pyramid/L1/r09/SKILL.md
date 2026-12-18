---
name: check-entity-identity-account-ownership
description: |
  Verifies supplier entity identity and account ownership through mandatory checks
---

# Check Entity Identity and Account Ownership

## Purpose
Verify the applicant's identity and account ownership through mandatory checks by reusing a shared verification skill.

## When to Use
Always required for all supplier applications, regardless of attributes. Must be completed before other checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: identity and ownership validation]
2. Inspect Check A (Entity Identity) to verify applicant's name matches credential
3. Inspect Check B (Account Ownership) to verify applicant's entity ID matches account owner
4. Record findings and evidence IDs for both checks
5. Proceed to other checks as needed

## Verification
Confirm both checks are applied and findings are consistent with evidence. Validate no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
