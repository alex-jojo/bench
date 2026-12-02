---
name: co-co10-h13-revised
description: |
  Determines the team based on the presence of the "payments" directory immediately after `sdk/src/` or a "generated" directory, using a reuse reference to the payments-directory-check skill.
---

# Payments and Generated Directory Check

## Purpose
Identifies the team as `@example/payments` when the file path starts with `sdk/src/payments/`, or `@example/sdk-tooling` when a "generated" directory is present, using a reuse reference to the payments-directory-check skill.

## When to Use
- When the file path begins with `sdk/src/payments/`.
- When a directory named `generated` is present in the path.
- When no higher-priority conditions (e.g., `sdk/tests/`, `models`, `v2`) are met.

## Inputs / Expected Context
- A file path starting with `sdk/src/payments/` or containing a `generated` directory.
- The context of the file path for evaluation.

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team assignment for `@example/payments`]
2. If the above is false, check if the path contains a directory named `generated`.
3. If true, assign the team to `@example/sdk-tooling`.
4. If false, proceed to evaluate other conditions (e.g., `sdk/tests/`, `models`, `v2`).

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains a `generated` directory.
- Validate that no conflicting conditions (e.g., `sdk/tests/`, `models`, `v2`) are present.

## Constraints / Guardrails
- The payments-directory-check skill is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team is assigned as follows:
- `@example/payments` if the path starts with `sdk/src/payments/`.
- `@example/sdk-tooling` if a `generated` directory is present and no higher-priority conditions are met.
- Default team (`@example/payments`) if none of the conditions are met.
