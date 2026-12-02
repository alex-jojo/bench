---
name: CO-co10-h15
description: |
  Determines the correct team for a file path by evaluating directory structure conditions and reusing the payments-directory-check skill for the payments module check.
---

# File Path Team Determination

## Purpose
Identifies the correct team for a file path by evaluating directory structure conditions and reusing the payments-directory-check skill for the payments module check.

## When to Use
- When determining the team for a file path in `sdk/src/`.
- When none of the higher-priority conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/` (e.g., `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: payments module validation]
   - Check if the path starts with `sdk/src/payments/` using the `payments-directory-check` skill.
   - If true, assign the team to `@example/payments`.
2. If false, evaluate other conditions (e.g., `sdk/tests/`, `generated`, `v2`, `models`).
3. If none of the conditions are met, reuse the `payments-directory-check` skill to determine the team.

## Verification
- Confirm the path starts with `sdk/src/payments/` or other conditions.
- Validate that the `payments-directory-check` skill correctly identifies the team for paths in the `payments` module.

## Constraints / Guardrails
- The `payments-directory-check` skill is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.py`, `.ts`) do not influence this determination.

## Output
The team is determined based on the file path and conditions. If the path starts with `sdk/src/payments/`, the team is `@example/payments`. Otherwise, the team is determined by other conditions.
