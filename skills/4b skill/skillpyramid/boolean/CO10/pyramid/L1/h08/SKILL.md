---
name: CO-co10-h08
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/` by reusing the `payments-directory-check` skill.
---

# CO-co10-h08: File Path Team Determination

## Purpose
Identifies the team as `@example/payments` when the file path starts with `sdk/src/payments/`, leveraging the `payments-directory-check` skill for directory validation.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When no higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: check payments directory]
2. Assign the team to `@example/payments` if the directory validation succeeds.
3. If the directory validation fails, proceed to evaluate other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/src/payments/`.
- Validate that the `payments-directory-check` skill correctly identifies the directory structure.
- Ensure no conflicting conditions (e.g., `sdk/tests/`, `generated`) override the primary check.

## Constraints / Guardrails
- The `payments-directory-check` skill is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path starts with `sdk/src/payments/`.
