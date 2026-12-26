---
name: CO-co10-h07
description: |
  Determines the team based on directory structure after `sdk/tests/` and reuses the `payments-directory-check` skill for src/payments paths.
---

# CO-co10-h07: Test Payments Team Determination

## Purpose
Identifies the team as `@example/payments` when the file path starts with `sdk/tests/payments/` or matches the `payments-directory-check` skill's criteria for `sdk/src/payments/`.

## When to Use
- When the file path begins with `sdk/tests/payments/`.
- When the `payments-directory-check` skill confirms the path starts with `sdk/src/payments/`.

## Inputs / Expected Context
- A file path starting with `sdk/tests/payments/` or `sdk/src/payments/`.

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: src/payments team validation]
2. If step 1 is true, assign team `@example/payments`.
3. If step 1 is false, check if the path starts with `sdk/tests/payments/`.
4. If true, assign team `@example/payments`.
5. If false, evaluate other conditions (e.g., `generated`, `v2`, `models`).

## Verification
- Confirm the path starts with `sdk/tests/payments/` or `sdk/src/payments/`.
- Validate that no conflicting conditions (e.g., `sdk/tests/`, `generated`) override the team assignment.

## Constraints / Guardrails
- The `payments-directory-check` skill is evaluated first in the hierarchy.
- Overrides are only applied if higher-priority conditions (e.g., `sdk/tests/`, `generated`) are met.
- File extensions (e.g., `.ts`, `.py`) do not influence this determination.

## Output
The team `@example/payments` is assigned when the path starts with `sdk/tests/payments/` or `sdk/src/payments/`.
