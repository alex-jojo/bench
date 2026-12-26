---
name: CO-co09-h13
description: |
  Reuses the payments-directory-check skill to determine team ownership for paths matching condition a
---

# Payments Path Team Assignment

## Purpose
Assigns paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to `@example/payments` using a shared atomic check.

## When to Use
- Paths beginning with `sdk/src/payments/`
- Paths beginning with `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path matches condition a | provides: payments team assignment]
2. Return the result from the payments-directory-check skill

## Verification
- Confirm paths like `sdk/src/payments/v1/generated/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

## Output
- `@example/payments` if path matches condition a
- Other conditions are evaluated only if condition a is not met
