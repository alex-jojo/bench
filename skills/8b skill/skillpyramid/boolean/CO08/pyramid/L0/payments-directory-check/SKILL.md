---
name: payments-directory-check
description: |
  Determines team ownership based on the presence of 'payments' directories in the path.
---

# Payments Directory Ownership

## Purpose
Assigns ownership to @example/payments for paths under `sdk/src/payments/` or `sdk/tests/payments/`.

## When to Use
When evaluating the team for a file path that starts with `sdk/src/payments/` or `sdk/tests/payments/`.

## Inputs / Expected Context
A file path string.

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. If true, assign to `@example/payments`.
3. If false, evaluate other conditions (handled by other skills).

## Verification
Confirm that paths under `sdk/src/payments/` or `sdk/tests/payments/` are labeled `@example/payments`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Other conditions (e.g., `generated`, `v2`, `models`) do not override condition a.

## Output
The team label `@example/payments`.
