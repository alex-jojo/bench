---
name: CO-co11-h02
description: |
  Determines team ownership by delegating to the payments-module-identifier skill for paths starting with `sdk/tests/payments/...`
---

# CO-co11-h02: Team Assignment for Test Payments Paths

## Purpose
Delegates team ownership determination to the `payments-module-identifier` skill for paths starting with `sdk/tests/payments/...`.

## When to Use
- File paths starting with `sdk/tests/payments/...`
- Paths where the `payments` directory is immediately after `sdk/tests/`

## Inputs / Expected Context
- File path relative to `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/tests/`

## Workflow
1. Check if the file path starts with `sdk/tests/payments/...`.
2. [reuse skill: payments-module-identifier | when: path starts with `sdk/tests/payments/...` | provides: team ownership based on `payments` directory presence]
3. Use the result from `payments-module-identifier` to assign the team.

## Verification
- Confirm the `payments` directory is immediately after `sdk/tests/`.
- Validate that the `payments-module-identifier` skill correctly returns `@example/payments` for matching paths.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/payments/...`.
- Does not override the `payments-module-identifier` skill's logic for deeper directory structures.

## Output
Team assignment from `payments-module-identifier` skill (`@example/payments` if `payments` is the immediate child of `sdk/tests/`).
