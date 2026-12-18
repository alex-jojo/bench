---
name: co-co01-h17
description: |
  Maps paths to team ownership using the determine-payments-ownership skill for payments paths, then defaults to quality for sdk/tests/ paths
---

# CO-co01-h17: Team Ownership Determination

## Purpose
Identifies team ownership for file paths by first checking if they match the payments module pattern, then defaults to quality for test paths.

## When to Use
- Paths requiring team ownership determination
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (handled by determine-payments-ownership)
- Paths starting with `sdk/tests/` without the payments directory

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override the payments priority

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If step 1 returns `@example/payments`, use that result
3. If step 1 does not apply, check if path starts with `sdk/tests/` (condition b)
4. If condition b is true, return `@example/quality`
5. If neither condition applies, defer to other rules

## Verification
- Confirm paths like `sdk/tests/payments/v2/models/file.py` return `@example/payments`
- Ensure paths like `sdk/tests/orders/file.py` return `@example/quality`
- Validate that paths not matching either condition are handled by other rules

## Constraints / Guardrails
- Payments paths take priority over test paths
- Only valid for paths within the sdk directory structure
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory

## Output
- `@example/payments` for paths matching payments pattern
- `@example/quality` for paths starting with `sdk/tests/`
- Delegates to other rules for paths not matching either condition
