---
name: CO-co11-h20
description: |
  Determines team ownership based on the presence of the `payments` directory structure, overriding other conditions like `generated` or `v2`.
---

# CO-co11-h20: Payments Module Identifier

## Purpose
Identifies the team ownership for files in the `sdk/src/payments/` or `sdk/tests/payments/` directory structure, overriding other conditions like `generated` or `v2`.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are exactly `payments`
- Overrides other conditions (e.g., `generated`, `v2`, `models`) if `payments` is the immediate child directory

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign team `@example/payments`.
3. Use [reuse skill: payments-module-identifier | when: path starts with payments | provides: team ownership] to delegate the check.
4. Ignore deeper directories like `v2`, `generated`, or `models` in this context.

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/`.
- Ensure no other conditions (e.g., `generated`, `v2`, `models`) override this rule.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
