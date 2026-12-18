---
name: check-entity-identity-account-ownership
description: |
  Verifies applicant identity and account ownership through mandatory checks by reusing foundational verification logic
---

# Check Entity Identity and Account Ownership

## Purpose
Verifies the applicant's identity and account ownership by reusing foundational verification logic from the entity identity and ownership check.

## When to Use
Always required for all supplier applications as a mandatory prerequisite. Must be completed before any attribute-conditioned checks (C-F).

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: identity and ownership validation]
2. Collect findings and evidence IDs from both Check A (Entity Identity) and Check B (Account Ownership)
3. Confirm both checks are applied and findings are consistent with evidence
4. Proceed to other attribute-conditioned checks (C-F) as needed

## Verification
Confirm both Check A and Check B are applied through the reused skill, with findings consistent with evidence. Validate no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Must be completed before any other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
