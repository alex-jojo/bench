---
name: verify-entity-identity-ownership
description: |
  Verifies applicant entity identity and account ownership through mandatory checks
---

# Entity Identity and Ownership Verification

## Purpose
Confirms the applicant's entity identity matches credentials and validates account ownership through entity ID comparison. This is a foundational, attribute-agnostic check required for all supplier applications.

## When to Use
Always required for all supplier applications, regardless of attributes. Must be completed before any other checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. Inspect Check A (Entity Identity) to verify applicant's name matches credential
2. Inspect Check B (Account Ownership) to verify applicant's entity ID matches account owner
3. Collect findings and evidence IDs for both checks
4. Return results for mandatory entity verification

## Verification
Confirm both Check A and Check B are applied and findings are consistent with evidence. Validate no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
