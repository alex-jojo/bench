---
name: co-co10-h01
description: |
  Determines team ownership using the shared path-team-assignment skill for consistent condition evaluation
---

# File Team Assignment

## Purpose
Assigns team ownership to files by delegating to the shared path-team-assignment skill, ensuring consistent condition evaluation priority (a > b > c/d/e > f).

## When to Use
- When determining ownership for files in `sdk/src/` or `sdk/tests/` directories
- When paths contain `payments`, `tests`, `generated`, `v2`, or `models` directories
- When files have `.py` extensions

## Inputs / Expected Context
- File path string

## Workflow
[reuse skill: path-team-assignment | when: determining team ownership | provides: priority-based path analysis]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/orders/v2/file.py` returns @example/quality
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling
- Default to @example/core for paths like `sdk/src/orders/file.txt`

## Constraints / Guardrails
- Relies on the shared path-team-assignment skill for condition priority (a > b > c/d/e > f)
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
