---
name: CO-co10-h11
description: |
  Determines the team based on the presence of the "payments" directory or "generated" directory in the file path.
---

# CO-co10-h11: File Path Team Determination

## Purpose
Identifies the team as `@example/payments` if the path starts with `sdk/src/payments/`, or `@example/sdk-tooling` if the path contains a `generated` directory. Falls back to `@example/core` if neither condition is met.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When the file path contains a directory named `generated`.
- When no higher-priority conditions (e.g., `sdk/src/payments/`) are met.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/orders/v2/generated/codecs/dispatch_codec.ts` or `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team payments]
2. If the above returns false, check if the path contains a directory named `generated`.
3. If `generated` is found, assign team `@example/sdk-tooling`.
4. If neither condition is met, assign team `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains `generated`.
- Validate that no conflicting conditions (e.g., `sdk/src/payments/`) override the `generated` check.
- Ensure the default team is applied when neither condition is met.

## Constraints / Guardrails
- The `payments-directory-check` is evaluated first in the hierarchy.
- The `generated` check only applies if `payments` is not satisfied.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team is assigned as follows:
- `@example/payments` if the path starts with `sdk/src/payments/`.
- `@example/sdk-tooling` if the path contains a `generated` directory.
- `@example/core` if neither condition is met.
