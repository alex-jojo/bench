---
name: payments-directory-check
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/`.
---

# Payments Directory Check

## Purpose
Identifies the team as `@example/payments` when the file path starts with `sdk/src/payments/`, regardless of deeper directories or file extensions.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When no higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`, or `models`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team assignment]
2. If the result is true, assign the team to `@example/payments`.
3. If false, proceed to evaluate other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/src/payments/`.
- Validate that no conflicting conditions (e.g., `sdk/tests/`, `generated`, `v2`) are present.

## Constraints / Guardrails
- This condition is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path starts with `sdk/src/payments/`.
