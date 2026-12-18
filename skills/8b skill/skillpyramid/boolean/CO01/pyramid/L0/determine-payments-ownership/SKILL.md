---
name: determine-payments-ownership
description: |
  Identifies team ownership for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` using a reusable condition check
---

# Determine Payments Ownership

## Purpose
Maps paths beginning with `sdk/src/payments/` or `sdk/tests/payments/` to the `@example/payments` team using a reusable condition check.

## When to Use
- Paths starting with `sdk/src/payments/` (condition a)
- Paths starting with `sdk/tests/payments/` (condition a)

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. Split the path by `/`
2. Check if the second directory component after `sdk/` is exactly `payments`
3. If true, return `@example/payments`
4. If false, [reuse skill: determine-payments-ownership | when: other conditions | provides: fallback ownership logic]

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` or `sdk/tests/payments/custom/codecs/test.py` return `@example/payments`
- Ensure paths like `sdk/src/orders/payments/file.py` (incorrect structure) are not matched

## Constraints / Guardrails
- Only valid for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory

## Output
- `@example/payments` for valid paths
- Delegates to fallback logic for paths not matching condition a
