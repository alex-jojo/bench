---
name: CO-co11-h16
description: |
  Identifies team ownership for files in the `sdk/tests/` directory, with priority to the `payments` module identifier when applicable.
---

# CO-co11-h16

## Purpose
Identifies team ownership for files in the `sdk/tests/` directory, with priority to the `payments` module identifier when applicable.

## When to Use
- Paths starting with `sdk/tests/`
- Paths that may also contain `payments` directory (e.g., `sdk/tests/payments/`)

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `tests/` or `payments/` as relevant

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team `@example/payments`]
2. If the above condition is not met, check if the path starts with `sdk/tests/`.
3. Assign team `@example/quality` if condition b is satisfied.

## Verification
- Confirm the path matches `sdk/tests/` or `sdk/tests/payments/`.
- Ensure the reuse reference to `payments-module-identifier` is correctly applied.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`.
- The `payments-module-identifier` check takes precedence over condition b if applicable.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` if the path starts with `sdk/tests/payments/`, otherwise `@example/quality`
