---
name: co-co01-h05
description: |
  Assigns test paths to core team with payments paths delegated to payments ownership logic
---

# CO-co01-h05: Test Team Ownership

## Purpose
Assigns file paths starting with `sdk/tests/` to the `@example/core` team, delegating `sdk/tests/payments/` paths to the payments ownership logic.

## When to Use
- Paths starting with `sdk/tests/` but not matching `sdk/tests/payments/`
- Paths that do not meet other conditions (c/d/e/f)

## Inputs / Expected Context
- File path string
- No conditions (c/d/e) or filename extensions (f) should override this rule unless explicitly handled

## Workflow
1. Check if the path starts with `sdk/tests/payments/`:
   - If yes, [reuse skill: determine-payments-ownership | when: payments path | provides: payments team ownership]
2. If not, check if the path starts with `sdk/tests/`:
   - If yes, return `@example/core`
3. If neither, defer to other conditions (c/d/e/f)

## Verification
- Confirm paths like `sdk/tests/unit/test_utils.py` return `@example/core`
- Ensure paths like `sdk/tests/payments/v2/models/test.py` use `determine-payments-ownership`
- Validate paths like `sdk/tests/generated/models/test.py` defer to other conditions

## Constraints / Guardrails
- Explicitly overrides conditions c/d/e/f for paths starting with `sdk/tests/` (except payments paths)
- Does not apply to paths starting with `sdk/src/` or `sdk/tests/payments/`
- Requires `determine-payments-ownership` to handle nested `payments` directories

## Output
- `@example/core` for general `sdk/tests/` paths
- Delegates to `determine-payments-ownership` for `sdk/tests/payments/` paths
- Delegates to other rules for paths not matching condition b
