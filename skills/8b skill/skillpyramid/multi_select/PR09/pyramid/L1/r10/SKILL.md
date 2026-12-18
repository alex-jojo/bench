---
name: multi-select-pr09-r10
description: |
  Applies core entity verification checks using shared reusable skill
---

# Supplier Application Review Rules

## Purpose
Apply core entity verification checks using a shared reusable skill for all supplier applications.

## When to Use
When reviewing supplier applications requiring mandatory entity verification checks.

## Inputs / Expected Context
- Application ID
- Applicant's name and credential
- Account owner's entity ID

## Workflow
1. [reuse skill: verify-entity-identity-ownership | when: entity verification required | provides: identity and ownership validation]
2. Submit report with findings from entity verification checks

## Verification
Confirm both Check A (Entity Identity) and Check B (Account Ownership) are applied and findings are consistent with evidence. Validate that no attribute dependencies affect these mandatory checks.

## Constraints / Guardrails
- Always required for all applications
- No attribute dependencies for checks A and B
- Must be completed before other checks
- Cannot be bypassed or conditional

## Output
Evidence IDs and findings for entity identity (Check A) and account ownership (Check B) verification
