---
name: check-entity-identity-account-ownership
description: |
  Core entity verification checks required for all supplier applications, delegating identity/ownership validation to a shared skill
---

# Check Entity Identity and Account Ownership

## Purpose
Verify the applicant's identity and account ownership through mandatory checks by reusing a shared validation skill.

## When to Use
Always required for all supplier applications, regardless of attributes. Must be completed before other checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: identity and ownership validation]
2. Record findings and evidence IDs from the shared verification skill
3. Proceed to other checks as needed

## Verification
Confirm entity verification is delegated to the shared skill and findings are consistent with evidence.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings from the shared entity verification process
