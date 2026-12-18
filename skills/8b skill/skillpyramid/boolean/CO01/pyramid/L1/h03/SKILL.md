---
name: co-co01-h03
description: |
  Determines team ownership for paths starting with `sdk/tests/payments/` by reusing the shared payments ownership logic
---

# CO-co01-h03: Payments Test Ownership

## Purpose
Identifies team ownership for paths starting with `sdk/tests/payments/` by reusing the shared payments ownership logic from determine-payments-ownership.

## When to Use
- Paths beginning with `sdk/tests/payments/` (condition a)
- When determining team ownership for test files in the payments module

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/tests/payments/ | provides: payments team ownership]
2. Returns the result from the reused skill

## Verification
- Confirm paths like `sdk/tests/payments/v2/models/test.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/test.py` are correctly mapped

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory

## Output
- `@example/payments` for valid paths
- Delegates to other rules for paths not matching condition a
