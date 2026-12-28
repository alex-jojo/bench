---
name: CO-co05-h17
description: |
  Determines team ownership for file paths under sdk/tests/payments/ by delegating to path-based-team-assignment
---

# CO-co05-h17: Payments Test Team Assignment

## Purpose
Assigns file paths under sdk/tests/payments/ to the payments team using standardized path analysis

## When to Use
- When evaluating test files in sdk/tests/payments/ directory
- When path structure matches payments module criteria
- When prioritizing payments directory over other conditions

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v1/generated/models/refund.test.ts")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path under sdk/tests/payments/ | provides: path-based team assignment]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .test.ts) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
