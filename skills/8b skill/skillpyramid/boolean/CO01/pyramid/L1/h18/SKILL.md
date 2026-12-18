---
name: co-co01-h18
description: |
  Determines team ownership for paths starting with sdk/src/payments/ or sdk/tests/payments/ by reusing shared logic
---

# CO-co01-h18: Payments Ownership Determination

## Purpose
Identifies team ownership for paths beginning with `sdk/src/payments/` or `sdk/tests/payments/` by reusing shared logic from a dedicated skill.

## When to Use
- When evaluating paths that start with `sdk/src/payments/` or `sdk/tests/payments/`
- When the path contains subdirectories like `v2`, `models`, or `generated` but still falls under the payments module

## Inputs / Expected Context
- File path string
- No filename extensions (`.py`) or other conditions (c/d/e) should override this rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. Return the result from the shared skill

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` or `sdk/tests/payments/custom/codecs/test.py` return `@example/payments`
- Ensure paths like `sdk/src/orders/payments/file.py` (incorrect structure) are not matched

## Constraints / Guardrails
- Only valid for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory

## Output
- `@example/payments` for valid paths
- Delegates to other rules for paths not matching condition a
