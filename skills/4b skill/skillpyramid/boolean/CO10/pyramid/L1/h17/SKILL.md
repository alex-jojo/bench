---
name: CO-co10-h17
description: |
  Determines the team for files in the `generated` directory, with a fallback to the payments-directory-check skill when applicable.
---

# CO-co10-h17: Generated Directory Team Determination

## Purpose
Identifies the team for files in the `generated` directory, with a fallback to the payments-directory-check skill when applicable.

## When to Use
- When the file path contains the `generated` directory.
- When the file path starts with `sdk/src/payments/` and no higher-priority conditions are met.

## Inputs / Expected Context
- A file path that may include the `generated` directory or start with `sdk/src/payments/`.

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ | provides: team determination]
2. If the path does not start with `sdk/src/payments/`, check if the directory contains `generated` (condition c).
3. If `generated` is present, assign the team to `@example/sdk-tooling`.
4. If no higher-priority conditions are met, proceed to evaluate other rules (e.g., `sdk/tests/`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/src/payments/` or contains the `generated` directory.
- Validate that the payments-directory-check skill is used first in the hierarchy.

## Constraints / Guardrails
- The payments-directory-check skill is evaluated first in the hierarchy.
- File extensions (e.g., `.py`, `.ts`) do not influence this determination.
- The `generated` directory takes precedence over other conditions when applicable.

## Output
The team is assigned as `@example/sdk-tooling` if the path contains the `generated` directory, or via the payments-directory-check skill if the path starts with `sdk/src/payments/`.
