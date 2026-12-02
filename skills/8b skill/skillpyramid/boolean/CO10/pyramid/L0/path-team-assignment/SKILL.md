---
name: path-team-assignment
description: |
  Determines team ownership based on path patterns using priority conditions a > b > c/d/e.
---

# Path Team Assignment

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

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
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true → @example/payments
2. Else, check if path starts with `sdk/tests/` (condition b)
   - If true → @example/quality
3. Else, check for any directory named `generated`, `v2`, or `models` (conditions c/d/e)
   - If true → @example/sdk-tooling
4. Else, check if filename ends with `.py` (condition f)
   - If true → @example/sdk-tooling
5. Default → @example/core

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
