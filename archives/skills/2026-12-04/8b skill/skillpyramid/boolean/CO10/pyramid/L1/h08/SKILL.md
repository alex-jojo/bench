---
name: CO-co10-h08
description: |
  The path `sdk/src/payments/v2/generated/models/refund.py` meets **condition a**, as the directory immediately after `sdk/src/` is `payments`. This directly maps to the team `@example/payments`.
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

## Workflow
[reuse skill: path-team-assignment | when: path evaluation | provides: team ownership]

## Verification
- Confirm paths like `sdk/src/payments/v2/file.py` return @example/payments
- Validate `sdk/tests/orders/v2/file.py` returns @example/quality
- Ensure `sdk/src/orders/generated/file.py` returns @example/sdk-tooling
- Default to @example/core for paths like `sdk/src/orders/file.txt`

## Constraints / Guardrails
- Delegates to shared path-team-assignment logic for consistent evaluation
- Does not handle nested `payments` directories or ambiguous path structures

## Output
- Team label: @example/payments, @example/quality, @example/sdk-tooling, or @example/core
