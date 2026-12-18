---
name: check-a-entity-identity
description: |
  Verifies entity identity by comparing applicant name with credential name
---

# Entity Identity Verification

## Purpose
Confirm that the applicant's name matches the name on the credential to verify entity identity.

## When to Use
- As the first step in all supplier application reviews
- Before inspecting any other checks

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)

## Workflow
1. Compare applicant_name with credential_name
2. Record verification result
3. Provide finding and evidence ID

## Verification
- Confirm applicant_name matches credential_name
- "pass" if match, "fail" if mismatch

## Constraints / Guardrails
- No attribute dependencies
- Must be inspected before any other checks
- Cannot be skipped or conditional

## Output
- Finding: "pass" or "fail"
- Evidence ID: Unique identifier for verification result

[reuse skill: check-a-entity-identity | when: entity identity verification required | provides: entity identity confirmation]
