---
name: payments-directory-check
description: |
  Determines team ownership based on paths starting with sdk/src/payments/ or sdk/tests/payments/
---

# Payments Directory Ownership Check

## Purpose
Identifies if a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, which consistently maps to `@example/payments`.

## When to Use
- Paths beginning with `sdk/src/payments/`
- Paths beginning with `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze

## Workflow
[reuse skill: payments-directory-check | when: path analysis | provides: payments directory check]
1. Split the path into directory components
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
3. If true, return `@example/payments` as the owning team
4. If false, proceed to evaluate other conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` also return `@example/payments`

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

## Output
- `@example/payments` if path matches condition a
- Other conditions are evaluated only if condition a is not met
