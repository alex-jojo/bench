---
name: check-a-identity
description: |
  Atomic skill for mandatory entity identity verification (Check A)
---

# Entity Identity Verification

## Purpose
Perform mandatory check A to verify applicant name matches credential.

## When to Use
- Always required for Check A

## Inputs / Expected Context
- Application ID
- `applicant_name` and `credential_name` for Check A

## Workflow
1. **Check A**: Verify applicant name matches credential using inspect tool
2. Return finding for Check A

## Verification
- Confirm name match in inspection evidence

## Constraints / Guardrails
- No attribute dependencies
- Must inspect Check A regardless of other checks

## Output
- Finding for Check A
- Evidence ID from inspection
