---
name: co-co01-h19
description: |
  Maps paths starting with `sdk/tests/` to the `@example/quality` team, overriding payments module mappings when applicable.
---

# CO-co01-h19: Quality Team Ownership

## Purpose
Maps paths beginning with `sdk/tests/` to the `@example/quality` team, overriding payments module mappings when applicable.

## When to Use
- Paths starting with `sdk/tests/` (condition b)
- Paths that do not match payments module conditions (a)

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. Check if the path starts with `sdk/tests/` (condition b)
2. [reuse skill: determine-payments-ownership | when: path starts with payments module | provides: payments team mapping]
3. If the above returns `@example/payments`, defer to other conditions
4. If not, return `@example/quality`

## Verification
- Confirm paths like `sdk/tests/unit_tests/test_utils.py` return `@example/quality`
- Ensure paths like `sdk/tests/payments/integration_tests.py` (payments module) defer to other conditions
- Validate paths like `sdk/tests/generated/models/file.py` (generated directory) defer to other conditions

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/`
- Explicitly overrides payments module mappings when condition b applies
- Does not apply to paths starting with `sdk/src/payments/`

## Output
- `@example/quality` for valid paths
- Delegates to other rules for paths not matching condition b
