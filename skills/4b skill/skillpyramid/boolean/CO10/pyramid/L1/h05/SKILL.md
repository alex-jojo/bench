---
name: CO-co10-h05
description: |
  Determines the team based on the presence of "payments" directory or "tests" prefix in the file path.
---

# CO-co10-h05: Team Determination for Test Paths

## Purpose
Identifies the team as `@example/payments` if the file path starts with `sdk/src/payments/`, or `@example/quality` if it starts with `sdk/tests/`. Prioritizes the "payments" check before "tests" to avoid conflicts.

## When to Use
- When the file path begins with `sdk/src/payments/` or `sdk/tests/`.
- When no other conditions (e.g., `generated`, `v2`, `models`) apply.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` or `sdk/tests/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`, `sdk/tests/orders/v1/custom/models/dispatch.test.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team @example/payments]
2. If the above is false, check if the path starts with `sdk/tests/`. If true, assign team to `@example/quality`.
3. If neither condition is met, evaluate other conditions (e.g., `generated`, `v2`, `models`) as per the rules.

## Verification
- Confirm the path starts with `sdk/src/payments/` or `sdk/tests/`.
- Validate that no conflicting conditions (e.g., `generated`, `v2`) are present.
- Ensure the reuse reference to `payments-directory-check` is correctly applied.

## Constraints / Guardrails
- The "payments" check is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned if the path starts with `sdk/src/payments/`, otherwise `@example/quality` if the path starts with `sdk/tests/`.
