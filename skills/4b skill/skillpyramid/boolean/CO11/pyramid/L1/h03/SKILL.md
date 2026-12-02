---
name: CO-co11-h03
description: |
  Determines team ownership for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` by delegating to a module identifier skill.
---

# CO-co11-h03: Payments Team Identifier

## Purpose
Identify the team ownership for files in the `sdk/src/payments/` or `sdk/tests/payments/` directory structure by delegating to a module identifier skill.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team ownership]
2. Use the output of the reused skill to determine the team.

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/`.
- Ensure the reused skill returns `@example/payments` when conditions are met.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Relies on the `payments-module-identifier` skill to handle directory structure analysis.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
