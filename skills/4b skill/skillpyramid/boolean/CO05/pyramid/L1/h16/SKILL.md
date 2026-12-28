---
name: CO-co05-h16
description: |
  Determines team ownership for test files using path-based logic with reuse reference
---

# CO-co05-h16

## Purpose
Assigns team ownership to test files based on path structure using a shared logic skill

## When to Use
- When determining team for test files in SDK test directories
- When path structure matches condition b (sdk/tests/)

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v1/generated/models/dispatch.test.ts")

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: team assignment]

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
