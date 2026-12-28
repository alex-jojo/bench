---
name: CO-co05-h10
description: |
  Determines team ownership for file paths using path-based logic with reuse reference
---

# CO-co05-h10

## Purpose
Assigns file paths to teams based on directory structure and filename rules using a shared path analysis skill.

## When to Use
- When determining team ownership for test files in SDK test directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/payments/v2/generated/models/test_refund.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path is sdk/tests/payments/v2/generated/models/test_refund.py | provides: team assignment based on path structure]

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
