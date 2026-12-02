---
name: CO-co09-h01
description: |
  Determines team ownership based on condition a using a reusable check for payments directory structure
---

# Path Ownership Determination

## Purpose
Identifies team ownership for paths matching condition a (payments directory structure) using a shared atomic capability.

## When to Use
- Paths beginning with `sdk/src/payments/`
- Paths beginning with `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path analysis | provides: condition a evaluation]
2. If condition a is satisfied, return `@example/payments` as the owning team
3. If condition a is not satisfied, proceed to evaluate other conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

## Output
- `@example/payments` if path matches condition a
- Other conditions are evaluated only if condition a is not met
