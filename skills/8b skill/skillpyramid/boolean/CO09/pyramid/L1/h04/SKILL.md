---
name: co-co09-h04
description: |
  Determines team ownership for paths starting with sdk/tests/payments/ by reusing the payments-directory-check skill for condition a evaluation
---

# Payments Test Ownership Check

## Purpose
Identifies if a path starts with `sdk/tests/payments/` (condition a) and returns `@example/payments` as the owning team.

## When to Use
- Paths beginning with `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/tests/payments/ | provides: condition a evaluation]
2. If the result is `@example/payments`, return that team
3. If condition a is not met, evaluate other conditions (b, c/d/e, f) in order

## Verification
- Confirm paths like `sdk/tests/payments/unit/test.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Relies on payments-directory-check to handle the core condition a logic

## Output
- `@example/payments` if path matches condition a
- Other conditions are evaluated only if condition a is not met
