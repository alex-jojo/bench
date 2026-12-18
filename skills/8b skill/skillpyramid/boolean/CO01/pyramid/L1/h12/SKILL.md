---
name: co-co01-h12
description: |
  Determines team ownership for test paths in the payments module by delegating to the shared payments ownership logic
---

# CO-co01-h12: Payments Test Ownership

## Purpose
Identifies team ownership for paths beginning with `sdk/tests/payments/` by delegating to the shared `determine-payments-ownership` skill, which prioritizes the "payments" module over other directory conditions.

## When to Use
- Paths starting with `sdk/tests/payments/` (condition a)
- When the "payments" module ownership rule should override other conditions like `generated`, `v2`, or `models`

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override the "payments" module rule

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/tests/payments/ | provides: payments module ownership]
2. Return the team assigned by the reused skill

## Verification
- Confirm paths like `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/models/generated/file.py` (with subdirectories) still return `@example/payments`

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Must delegate to `determine-payments-ownership` for consistent module prioritization

## Output
- `@example/payments` for valid paths
- Delegates to other rules for paths not matching condition a
