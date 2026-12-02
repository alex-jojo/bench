---
name: CO-co11-h12
description: |
  Determines team ownership based on directory structure, using a reusable module for payments detection.
---

# CO-co11-h12: Team Identifier for Test Paths

## Purpose
Identifies the correct team for file paths starting with `sdk/tests/payments/` by leveraging a reusable module for payments directory detection.

## When to Use
- Paths starting with `sdk/tests/payments/`
- Paths where the `payments` directory is immediately after `sdk/tests/`

## Inputs / Expected Context
- File path relative to `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/tests/`

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/tests/payments/` | provides: payments directory detection]
   - If the `payments` directory is immediately after `sdk/tests/`, assign team `@example/payments`.
2. If the above condition is not met, check if the path starts with `sdk/tests/`.
   - If true, assign team `@example/core`.
   - If false, fallback to default team logic (not applicable in this context).

## Verification
- Confirm the `payments` directory is immediately after `sdk/tests/` using the reusable module.
- Ensure the path starts with `sdk/tests/` when the module does not apply.

## Constraints / Guardrails
- The reusable module takes precedence over condition b when applicable.
- Only applies to paths starting with `sdk/tests/payments/` or `sdk/tests/`.

## Output
`@example/payments` if the `payments` directory is immediately after `sdk/tests/`, otherwise `@example/core`.
