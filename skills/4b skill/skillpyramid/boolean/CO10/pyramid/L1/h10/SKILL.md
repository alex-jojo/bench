---
name: CO-co10-h10
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/` or the "tests" directory under `sdk/`.
---

# CO-co10-h10

## Purpose
Identifies the team as `@example/quality` when the file path starts with `sdk/tests/`, while also checking for the `payments` directory under `sdk/src/` to avoid conflicts.

## When to Use
- When the file path begins with `sdk/tests/`.
- When no higher-priority conditions (e.g., `sdk/src/payments/`, `generated`, `v2`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/tests/` (e.g., `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`).

## Workflow
1. Check if the path starts with `sdk/tests/`.
2. If true, assign the team to `@example/quality`.
3. If false, evaluate other conditions (e.g., `sdk/src/payments/`, `generated`, `v2`).
4. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team assignment for `@example/payments`]

## Verification
- Confirm the path starts with `sdk/tests/`.
- Validate that no conflicting conditions (e.g., `sdk/src/payments/`, `generated`, `v2`) are present.

## Constraints / Guardrails
- This condition is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/src/payments/`, `generated`) are met.
- File extensions (e.g., `.py`, `.ts`) do not influence this determination.

## Output
The team `@example/quality` is assigned when the path starts with `sdk/tests/`, unless a higher-priority condition (e.g., `sdk/src/payments/`) is met.
