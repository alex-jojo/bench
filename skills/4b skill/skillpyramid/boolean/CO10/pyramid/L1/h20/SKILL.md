---
name: CO-co10-h20
description: |
  Determines the team for file paths starting with `sdk/src/payments/` using the payments-directory-check skill.
---

# CO-co10-h20: Payments Path Team Determination

## Purpose
Identifies the team as `@example/payments` when the file path begins with `sdk/src/payments/` by delegating to the payments-directory-check skill.

## When to Use
- When the file path starts with `sdk/src/payments/`.
- When no higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`, or `models`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
[reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team determination]
If the path does not start with `sdk/src/payments/`, proceed to evaluate other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/src/payments/`.
- Validate that no conflicting conditions (e.g., `sdk/tests/`, `generated`) are present.

## Constraints / Guardrails
- This condition is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path starts with `sdk/src/payments/`.
