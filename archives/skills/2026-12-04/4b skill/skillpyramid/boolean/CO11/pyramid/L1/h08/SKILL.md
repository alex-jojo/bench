---
name: CO-co11-h08
description: |
  Determines the team for file paths starting with `sdk/tests/payments/` by checking the immediate directory structure.
---

# CO-co11-h08: Payments Team Identifier

## Purpose
Identify the team ownership for files in the `sdk/tests/payments/` directory structure using a reusable module.

## When to Use
- Paths starting with `sdk/tests/payments/`
- Directories immediately after `sdk/tests/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/tests/payments/` | provides: team assignment]
2. If the directory immediately after `sdk/tests/` is `payments`, assign team `@example/payments`.
3. Ignore deeper directories like `v2`, `generated`, or `models` in this context.

## Verification
- Confirm the directory structure matches `sdk/tests/payments/`.
- Ensure the reuse reference correctly delegates to `payments-module-identifier`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/tests/payments/`
