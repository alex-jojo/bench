---
name: CO-co05-h11
description: |
  Determines team ownership for file paths using a reusable path-based assignment logic
---

# CO-co05-h11: File Path Team Assignment

## Purpose
Delegates file path analysis to a shared team assignment skill for consistent team ownership determination

## When to Use
- When analyzing file paths for team ownership in SDK source/test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/src/payments/v1/generated/models/refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path structure | provides: team assignment]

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
