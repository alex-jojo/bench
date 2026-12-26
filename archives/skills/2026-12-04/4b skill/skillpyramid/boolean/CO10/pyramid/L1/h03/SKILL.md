---
name: CO-co10-h03
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/tests/`.
---

# Payments Tests Directory Check

## Purpose
Identifies the team as `@example/payments` when the file path begins with `sdk/tests/payments/`, using a shared directory validation mechanism.

## When to Use
- When the file path begins with `sdk/tests/payments/`.
- When no higher-priority conditions (e.g., `generated`, `v2`, or `models`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/tests/payments/` (e.g., `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`).

## Workflow
1. Check if the path starts with `sdk/tests/payments/`.
2. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: payments directory validation]
3. If the path starts with `sdk/tests/payments/`, assign the team to `@example/payments`.
4. If false, proceed to evaluate other conditions (e.g., `generated`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/tests/payments/`.
- Validate that no conflicting conditions (e.g., `generated`, `v2`) are present.

## Constraints / Guardrails
- This condition is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `generated`) are met.
- File extensions (e.g., `.test.ts`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path begins with `sdk/tests/payments/`.
