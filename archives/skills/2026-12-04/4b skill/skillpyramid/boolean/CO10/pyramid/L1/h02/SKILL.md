---
name: CO-co10-h02
description: |
  Determines the team based on the file path, prioritizing `sdk/tests/` and checking for `sdk/src/payments/` via a reusable check.
---

# CO-co10-h02: Test Path Team Determination

## Purpose
Identifies the team as `@example/quality` when the path starts with `sdk/tests/`, or uses a reusable check for `sdk/src/payments/` paths.

## When to Use
- When the file path begins with `sdk/tests/`.
- When the path starts with `sdk/src/payments/` (via reusable check).
- When no higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/tests/` or `sdk/src/payments/` (e.g., `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team @example/payments]
2. If the above check fails, check if the path starts with `sdk/tests/`. If true, assign the team to `@example/quality`.
3. If none of the above apply, evaluate other conditions (e.g., `generated`, `v2`, `models`) in order of priority.
4. If no conditions apply, use the default team `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` or `sdk/tests/`.
- Validate that the reusable check correctly delegates to `@example/payments` for `sdk/src/payments/` paths.
- Ensure the logic prioritizes `sdk/tests/` over `sdk/src/payments/` when both are present.

## Constraints / Guardrails
- The `payments-directory-check` skill is evaluated first in the hierarchy.
- `sdk/tests/` takes precedence over `sdk/src/payments/` when both are present.
- File extensions (e.g., `.test.ts`, `.py`) do not influence this determination.

## Output
The team is assigned as follows:
- `@example/payments` if the path starts with `sdk/src/payments/`.
- `@example/quality` if the path starts with `sdk/tests/`.
- Default team `@example/core` if no conditions apply.
