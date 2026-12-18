---
name: co-co01-h14
description: |
  Determines team ownership by delegating to the shared payments ownership rule for paths starting with sdk/src/payments/ or sdk/tests/payments/
---

# CO-co01-h14: Payments Ownership Rule

## Purpose
Identifies team ownership for paths matching the payments module pattern by delegating to a shared skill for consistent behavior.

## When to Use
- Paths starting with `sdk/src/payments/` (condition a)
- Paths starting with `sdk/tests/payments/` (condition a)

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. Split the path by `/`
2. Check if the second directory component after `sdk/` is exactly `payments` (condition a)
3. [reuse skill: determine-payments-ownership | when: condition a | provides: payments team ownership]
4. If condition a is not met, defer to other ownership rules

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` or `sdk/tests/payments/custom/codecs/test.py` return `@example/payments` via the reused skill
- Ensure paths like `sdk/src/orders/payments/file.py` (incorrect structure) are not matched

## Constraints / Guardrails
- Only valid for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory
