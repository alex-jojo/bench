---
name: CO-co10-h04
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/` or other conditions.
---

# CO-co10-h04: Team Determination

## Purpose
Identifies the correct team for a file path by evaluating directory structure rules, prioritizing `payments` checks first.

## When to Use
- When the file path starts with `sdk/src/payments/`.
- When the path contains `generated`, `v2`, or `models` directories.
- When no higher-priority conditions are met, defaulting to `@example/core`.

## Inputs / Expected Context
- A file path (e.g., `sdk/src/orders/v1/generated/models/dispatch.py` or `sdk/src/payments/v2/custom/codecs/refund_codec.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team payments]
   - If true, assign team `@example/payments`.
2. Else, check if the path contains `generated` (condition c), `v2` (condition d), or `models` (condition e).
3. If none of the above, default to `@example/core`.

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains `generated`, `v2`, or `models`.
- Validate that no conflicting conditions (e.g., `sdk/tests/`) override the priority order.

## Constraints / Guardrails
- `payments-directory-check` is evaluated first in the hierarchy.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.
- `generated`, `v2`, and `models` are evaluated in order of priority.

## Output
The team is assigned based on the file path's directory structure: `@example/payments` for `sdk/src/payments/`, `@example/core` otherwise.
