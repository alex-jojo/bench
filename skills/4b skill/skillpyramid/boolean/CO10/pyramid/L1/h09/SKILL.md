---
name: CO-co10-h09
description: |
  Determines the team based on the file path structure, prioritizing `sdk/src/payments/` and `sdk/tests/` conditions.
---

# CO-co10-h09: File Path Team Determination

## Purpose
Identifies the team based on the file path structure, prioritizing `sdk/src/payments/` and `sdk/tests/` conditions.

## When to Use
- When evaluating file paths for team assignment.
- When the path starts with `sdk/src/payments/` or `sdk/tests/`.
- When other conditions like `generated`, `v2`, or `models` are present.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.ts` or `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team determination for `@example/payments`]
2. If the above check fails, check if the path starts with `sdk/tests/`. If true, assign team `@example/quality`.
3. If neither condition is met, evaluate for `generated`, `v2`, or `models` directories.
4. If none of the above conditions are met, default to `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` or `sdk/tests/`.
- Validate that no conflicting conditions (e.g., `generated`, `v2`) override the priority order.
- Ensure the reuse reference to `payments-directory-check` is correctly integrated.

## Constraints / Guardrails
- `payments-directory-check` is evaluated first in the hierarchy.
- `sdk/tests/` takes precedence over `generated`, `v2`, or `models` if both are present.
- File extensions (e.g., `.ts`, `.py`) do not influence team assignment.

## Output
The team assigned based on the file path structure: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.
