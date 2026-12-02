---
name: CO-co10-h09
description: |
  Delegates team assignment logic to the shared path-team-assignment skill using priority-based condition evaluation.
---

# CO-co10-h09 Team Assignment

## Purpose
Determines team ownership for files by reusing the shared path-team-assignment logic with priority conditions a > b > c/d/e > f.

## When to Use
- For files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `payments`, `tests`, `generated`, `v2`, or `models` directories
- When files have `.py` extensions

## Inputs / Expected Context
- File path string
- Team ownership rules from path-team-assignment

## Workflow
[reuse skill: path-team-assignment | when: path evaluation | provides: team assignment]

## Verification
- Confirm paths like `sdk/tests/orders/v2/file.py` return @example/quality
- Validate `sdk/tests/payments/v2/file.py` returns @example/payments
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling
- Default to @example/core for paths like `sdk/src/orders/file.txt`

## Constraints / Guardrails
- Strictly follows shared condition priority order (a > b > c/d/e > f)
- No local condition checking; fully delegates to shared skill
- Maintains original team mapping logic from path-team-assignment

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
