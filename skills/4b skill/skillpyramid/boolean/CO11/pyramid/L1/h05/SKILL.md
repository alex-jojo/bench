---
name: CO-co11-h05
description: |
  Assigns the team `@example/quality` for paths starting with `sdk/tests/`, with a fallback to `payments-module-identifier` when the directory immediately after `sdk/tests/` is `payments`.
---

# CO-co11-h05

## Purpose
Assigns the team `@example/quality` for paths starting with `sdk/tests/`, with a fallback to `payments-module-identifier` when the directory immediately after `sdk/tests/` is `payments`.

## When to Use
- Paths starting with `sdk/tests/`
- Paths where the directory immediately after `sdk/tests/` is `payments`

## Inputs / Expected Context
- File path relative to `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/tests/`

## Workflow
1. Check if the directory immediately after `sdk/tests/` is `payments`. If so, reuse `payments-module-identifier` to determine the team.
2. Else, check if the path starts with `sdk/tests/`, assign team `@example/quality`.

## Verification
- Confirm the directory immediately after `sdk/tests/` is `payments` for reuse of `payments-module-identifier`.
- Ensure paths not in `sdk/tests/payments/` trigger condition b for `@example/quality`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`.
- `payments-module-identifier` takes precedence when the directory after `sdk/tests/` is `payments`.

## Output
`@example/quality` for paths starting with `sdk/tests/`, or result from `payments-module-identifier` when the directory after `sdk/tests/` is `payments`.

[reuse skill: payments-module-identifier | when: directory after sdk/tests/ is payments | provides: team assignment]
