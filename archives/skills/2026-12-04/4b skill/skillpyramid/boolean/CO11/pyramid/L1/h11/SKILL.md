---
name: co-co11-h11-revised
description: |
  Determines team ownership based on the presence of the `payments` directory immediately after `sdk/src/` or `sdk/tests/`, overriding other conditions like `generated` or `models`.
---

# Payments Module Identifier for Test Files

## Purpose
Identifies the correct team for test files by checking if the `payments` directory is immediately after `sdk/src/` or `sdk/tests/`.

## When to Use
- Test files in paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign team `@example/payments`.
[reuse skill: payments-module-identifier | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team ownership for payments directory]

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/`.
- Ensure the `payments` directory is the immediate child of `sdk/src/` or `sdk/tests/`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
