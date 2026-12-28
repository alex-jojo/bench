---
name: CO-co05-h19
description: |
  Determines team ownership for file paths using a reusable path-based logic skill
---

# CO-co05-h19: Path-Based Team Assignment

## Purpose
Delegate team assignment logic to a standardized path-based analysis skill

## When to Use
- When determining team ownership for file paths in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/custom/models/refund.test.ts")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: determining team ownership | provides: path-based team assignment logic]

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
