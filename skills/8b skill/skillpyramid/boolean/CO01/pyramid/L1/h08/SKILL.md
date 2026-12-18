---
name: co-co01-h08
description: |
  Assigns test paths to quality team or delegates payments ownership to dedicated rule
---

# CO-co01-h08: Test Team Ownership

## Purpose
Assigns file paths starting with `sdk/tests/` to the `@example/quality` team, delegating payments-specific paths to the dedicated payments ownership rule.

## When to Use
- Paths starting with `sdk/tests/` (condition b)
- Paths starting with `sdk/tests/payments/` (delegates to payments ownership rule)

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule unless explicitly handled

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/tests/payments/ | provides: payments team ownership]
2. If not matched, return `@example/quality`

## Verification
- Confirm paths like `sdk/tests/payments/v2/models/test.py` delegate to `@example/payments`
- Ensure paths like `sdk/tests/orders/test.py` return `@example/quality`
- Validate paths like `sdk/tests/payments/generated/test.py` correctly use the payments rule

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/` or `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e for paths matching condition b
- Does not apply to paths starting with `sdk/src/` or other directories

## Output
- `@example/payments` for paths starting with `sdk/tests/payments/`
- `@example/quality` for paths starting with `sdk/tests/` but not matching payments
- Delegates to other rules for paths not matching condition b
