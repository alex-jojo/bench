---
name: CO-co10-h18
description: |
  Determines the team based on the presence of the "payments" directory first, then checks for "generated" if "payments" is not applicable.
---

# CO-co10-h18: Generated Directory Check

## Purpose
Identifies the team as `@example/core` when the file path contains a `generated` directory component, after verifying that no higher-priority conditions (e.g., `payments`) apply.

## When to Use
- When the file path does not start with `sdk/src/payments/`.
- When the `generated` directory component is present in any directory level.

## Inputs / Expected Context
- A file path that does not start with `sdk/src/payments/` (e.g., `sdk/src/orders/v1/generated/models/dispatch.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team is payments]
2. If the above check returns false, check if any directory component is `generated`.
3. If `generated` is found, assign the team to `@example/core`.
4. If no conditions apply, use the default team assignment.

## Verification
- Confirm the path does not start with `sdk/src/payments/`.
- Validate that `generated` is present in the path if no higher-priority conditions are met.

## Constraints / Guardrails
- This condition is evaluated only after the `payments` check fails.
- The `generated` check is prioritized over other conditions like `v2` or `models` if they apply.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/core` is assigned when the path contains a `generated` directory component and no higher-priority conditions (e.g., `payments`) are met.
