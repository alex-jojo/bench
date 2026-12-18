---
name: always-applicable-checks
description: |
  Verifies entity identity and account ownership for all supplier applications using reusable components
---

# Always Applicable Checks

## Purpose
Verifies the applicant's entity identity and account ownership, which are required for all supplier applications regardless of other attributes. This skill reuses the entity identity verification component from check-a-entity-identity.

## When to Use
Always required. These checks must be performed for every application to confirm the applicant's legitimacy and account ownership.

## Inputs / Expected Context
- Applicant's entity name and credential
- Account owner's entity ID
- Applicant's entity ID

## Workflow
1. [reuse skill: check-a-entity-identity | when: entity identity verification | provides: entity name matching]
2. **Account Ownership Check (Check B)**: Verify that the applicant's entity ID matches the account owner's entity ID.

## Verification
- Confirm that both checks are performed and findings are consistent.
- Ensure no attribute dependencies affect the applicability of these checks.

## Constraints / Guardrails
- These checks must be executed regardless of other application attributes.
- No exceptions or conditional dependencies are allowed for these checks.

## Output
- Findings from Check A and Check B, confirming entity identity and account ownership.
