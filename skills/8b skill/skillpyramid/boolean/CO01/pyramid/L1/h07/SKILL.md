---
name: co-co01-h07
description: |
  Determines team ownership for paths under `sdk/tests/payments/` by reusing the shared `determine-payments-ownership` skill
---

# CO-co01-h07: Payments Ownership Determination

## Purpose
Determines team ownership for paths under `sdk/tests/payments/` by reusing the shared `determine-payments-ownership` skill.

## When to Use
- Paths starting with `sdk/tests/payments/` (condition a)
- When the shared payments ownership logic is available

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. Split the path by `/`
2. [reuse skill: determine-payments-ownership | when: condition a | provides: @example/payments]
3. If condition a is not met, defer to other conditions

## Verification
- Confirm paths like `sdk/tests/payments/unit_tests/test.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/v2/models/file.py` (with subdirectories) still return `@example/payments`

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Requires the `determine-payments-ownership` skill to be available

## Output
- `@example/payments` for valid paths
- Delegates to other rules for paths not matching condition a
