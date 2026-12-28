---
name: CO-co05-h12
description: |
  Determines team ownership for file paths using reusable path-based logic
---

# CO-co05-h12: File Path Team Assignment

## Purpose
Delegates team assignment based on file path structure using a shared reusable capability

## When to Use
- When determining team ownership for SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
1. [reuse skill: path-based-team-assignment | when: file path structure contains specific directory components | provides: team assignment based on path conditions]
2. The reusable skill evaluates conditions a (payments directory), b (sdk/tests/), c (generated), d (v2), e (models), and default to determine the team

## Verification
- Confirm team assignment matches observed feedback for test cases
- Validate condition priority order (a > b > c > d > e > default)
- Ensure filename extensions (e.g., .py) are only relevant for condition f

## Constraints / Guardrails
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Output
- Team assignment label (@example/payments, @example/quality, @example/sdk-tooling, @example/core)
