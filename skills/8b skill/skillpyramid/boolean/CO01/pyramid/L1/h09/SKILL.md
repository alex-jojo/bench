---
name: co-co01-h09
description: |
  Identifies team ownership for paths starting with sdk/tests/ by delegating payments-specific logic to a shared skill
---

# Skill Induction

## Purpose
Maps paths beginning with `sdk/tests/` to the appropriate team, using shared payments ownership logic for payments-specific subpaths.

## When to Use
- Paths starting with `sdk/tests/payments/` (delegates to determine-payments-ownership)
- Paths starting with `sdk/tests/` (condition b)

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule unless explicitly handled

## Workflow
1. Split the path by `/`
2. Check if the second directory component after `sdk/` is exactly `payments` (condition a)
3. If true, [reuse skill: determine-payments-ownership | when: payments directory | provides: payments team ownership]
4. If false, check if the path starts with `sdk/tests/` (condition b)
5. If true, return `@example/quality`
6. If false, defer to other conditions (c/d/e/f)

## Verification
- Confirm paths like `sdk/tests/payments/v2/models/file.py` return `@example/payments` via reuse
- Ensure paths like `sdk/tests/orders/file.py` return `@example/quality`
- Validate paths like `sdk/tests/generated/file.py` are evaluated after condition b

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/` or `sdk/tests/payments/`
- Explicitly overrides conditions c/d/e even if `generated`, `v2`, or `models` directories exist
- Does not apply to paths starting with `sdk/src/` or other root directories

## Output
- `@example/payments` for paths matching condition a (via reuse)
- `@example/quality` for paths matching condition b
- Delegates to other rules for paths not matching either condition
