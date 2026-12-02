---
name: co-co10-h13
description: |
  Determines team ownership using shared condition evaluation logic
---

# Team Ownership Determination

## Purpose
Assigns team ownership based on path patterns using a prioritized condition evaluation system.

## When to Use
- When determining ownership for files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `payments`, `tests`, `generated`, `v2`, or `models` directories
- When files have `.py` extensions

## Inputs / Expected Context
- File path string
- Team ownership rules: 
  - a: payments directory (sdk/src/payments/ or sdk/tests/payments/)
  - b: tests directory (sdk/tests/)
  - c/d/e: generated/v2/models directories (any depth)
  - f: .py files

## Workflow
[reuse skill: path-team-assignment | when: path evaluation needed | provides: team assignment]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/orders/v2/file.py` returns @example/quality
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling
- Default to @example/core for paths like `sdk/src/orders/file.txt`

## Constraints / Guardrails
- Conditions are evaluated in strict priority order (a > b > c/d/e > f)
- .py files only trigger team assignment if no higher-priority conditions apply
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
