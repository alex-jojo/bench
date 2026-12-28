---
name: CO-co05-h13
description: |
  Determines team ownership for test files using path-based logic with reuse of shared capability
---

# CO-co05-h13: Test File Team Assignment

## Purpose
Assigns test files to the @example/quality team when paths start with sdk/tests/ using shared path analysis logic

## When to Use
- When evaluating team ownership for test files in SDK test directories
- When path structure matches sdk/tests/ pattern
- When needing to delegate path analysis to shared capability

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v2/generated/models/dispatch.test.ts")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: path-based team assignment]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .ts) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
