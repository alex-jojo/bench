---
name: CO-co10-h06
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/` and checks for higher-priority conditions like `v2` if the payments directory is not present.
---

# CO-co10-h06: Payments and V2 Team Determination

## Purpose
Identifies the team as `@example/payments` when the file path starts with `sdk/src/payments/`. If the payments directory is not present, checks for the `v2` directory component to determine the team as `@example/sdk-tooling`.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When the payments directory is not present, and the path contains a `v2` directory component.

## Inputs / Expected Context
- A file path that may start with `sdk/src/payments/` or contain a `v2` directory component (e.g., `sdk/src/payments/v2/custom/models/refund.py`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: payments directory check]
2. If the payments directory is present, assign the team to `@example/payments`.
3. If the payments directory is not present, check for the presence of the `v2` directory component.
4. If the `v2` directory is present, assign the team to `@example/sdk-tooling`.
5. If neither condition is met, use the default team determination logic.

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains a `v2` directory component.
- Validate that the payments directory check is evaluated first, followed by the `v2` check.

## Constraints / Guardrails
- The payments directory check is evaluated first in the hierarchy.
- The `v2` check is only applied if the payments directory is not present.
- File extensions (e.g., `.py`, `.ts`) do not influence this determination.

## Output
- `@example/payments` if the path starts with `sdk/src/payments/`.
- `@example/sdk-tooling` if the `v2` directory component is present and the payments directory is not.
