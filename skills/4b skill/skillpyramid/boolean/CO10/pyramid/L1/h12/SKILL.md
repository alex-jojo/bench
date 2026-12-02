---
name: CO-co10-h12
description: |
  Determines the team as `@example/payments` when the file path starts with `sdk/src/payments/` by reusing the payments-directory-check skill.
---

# CO-co10-h12

## Purpose
Determines the team as `@example/payments` when the file path starts with `sdk/src/payments/` by reusing the payments-directory-check skill.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When no higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team assignment]
2. If the reuse skill returns `@example/payments`, confirm the team assignment.
3. If the reuse skill returns a different team, proceed to evaluate other conditions (e.g., `sdk/tests/`, `generated`, `v2`).

## Verification
- Confirm the reuse skill returns `@example/payments` for paths starting with `sdk/src/payments/`.
- Validate that no conflicting conditions (e.g., `sdk/tests/`, `generated`) override this determination.

## Constraints / Guardrails
- The payments-directory-check skill is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path starts with `sdk/src/payments/`.
