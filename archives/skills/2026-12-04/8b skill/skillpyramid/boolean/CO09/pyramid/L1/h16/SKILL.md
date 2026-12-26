---
name: CO-co09-h16
description: |
  Determines team ownership using the payments-directory-check skill for paths starting with sdk/src/payments/ or sdk/tests/payments/
---

# Payments Team Ownership Rule

## Purpose
Identifies if a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, which consistently maps to `@example/payments` using a shared validation skill.

## When to Use
- Paths beginning with `sdk/src/payments/`
- Paths beginning with `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments directory validation]
2. If condition a is satisfied, return `@example/payments` as the owning team
3. If false, proceed to evaluate other conditions (b, c/d/e, f)

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

## Output
- `@example/payments` if path matches condition a
- Other conditions are evaluated only if condition a is not met
