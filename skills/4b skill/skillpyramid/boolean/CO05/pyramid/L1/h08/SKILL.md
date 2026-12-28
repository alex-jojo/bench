---
name: CO-co05-h08
description: |
  Determines team ownership using a reusable path-based logic skill
---

# Path-Based Team Assignment for CO-co05-h08

## Purpose
Delegates team assignment logic to a shared path-based analysis skill

## When to Use
- When determining team ownership for test files in SDK directories
- When path structure contains specific directory components
- When filename extensions indicate language-specific handling

## Inputs / Expected Context
- File path string (e.g., "sdk/tests/orders/v1/custom/models/test_dispatch.py")
- Priority order of conditions: a → b → c → d → e → default

## Workflow
[reuse skill: path-based-team-assignment | when: file path analysis | provides: team assignment logic]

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
