---
name: always-applicable-checks
description: |
  Reusable skill for mandatory checks A in all supplier applications
---

# Always Applicable Checks

## Purpose
Verify entity identity for all supplier applications, regardless of other attributes.

## When to Use
- For every supplier application review
- Before inspecting any other checks

## Inputs / Expected Context
- Applicant's name (applicant_name)
- Credential name (credential_name)

## Workflow
1. [reuse skill: check-a-entity-identity | when: always | provides: entity verification]
2. Confirm check is consistent with findings

## Verification
- Check A: Confirm applicant_name matches credential_name
- "pass" if match, "fail" if mismatch

## Constraints / Guardrails
- No attribute dependencies
- Must be inspected before any other checks
- Cannot be skipped or conditional

## Output
- Finding: "pass" or "fail"
- Evidence ID: Unique identifier for verification result
