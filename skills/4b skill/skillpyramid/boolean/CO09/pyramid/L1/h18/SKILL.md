---
name: CO-co09-h18
description: |
  Determine team ownership for test files in payments directory by delegating to shared path analysis
---

# CO-co09-h18: Team Assignment for Payments Test Files

## Purpose
Delegates path-based team assignment to a shared capability for test files in payments directories.

## When to Use
- For test files in sdk/tests/payments/ directory
- When evaluating paths with payments directory after sdk/tests/
- For paths containing generated, v2, or models directories

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: file path structure | provides: team ownership determination]

## Verification
- Confirm team assignments match observed feedback
- Validate condition priority hierarchy (a > b > c > d > e > f)
- Test paths with varying directory components

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Avoid conflicting team assignments between conditions

## Output
- Team ownership label: "@example/payments", "@example/quality", "@example/sdk-tooling", or "@example/core"
