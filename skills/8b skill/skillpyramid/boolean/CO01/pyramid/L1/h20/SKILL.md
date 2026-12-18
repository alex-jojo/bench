---
name: co-co01-h20
description: |
  Routes test paths to quality team while delegating payments-specific paths to shared ownership logic
---

# CO-co01-h20: SDK Test Ownership

## Purpose
Maps paths beginning with `sdk/tests/` to the `@example/quality` team, delegating payments-specific paths to a shared ownership determination skill.

## When to Use
- Paths starting with `sdk/tests/` but not matching more specific payments rules
- Paths that do not match conditions involving `generated`, `v2`, or `models` directories

## Inputs / Expected Context
- File path string
- No filename extensions (f) should override this rule
- Must not match payments-specific paths handled by the shared skill

## Workflow
1. Split the path by `/`
2. Check if the path starts with `sdk/tests/payments/`:
   - [reuse skill: determine-payments-ownership | when: path starts with `sdk/tests/payments/` | provides: payments team ownership]
3. If not, check if the path starts with `sdk/tests/`:
   - Return `@example/quality`
4. If neither, defer to other conditions

## Verification
- Confirm paths like `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` return `@example/quality`
- Ensure paths like `sdk/tests/payments/custom/codecs/test.py` are handled by the shared payments rule
- Validate that `generated`, `v2`, or `models` directories do not override this rule unless explicitly handled

## Constraints / Guardrails
- Only valid for paths starting with `sdk/tests/` that do not match payments-specific rules
- Explicitly overrides conditions c/d/e unless explicitly handled
- Does not apply to paths starting with `sdk/src/` or `sdk/tests/payments/`

## Output
- `@example/quality` for general test paths
- Delegates payments-specific paths to the shared determine-payments-ownership skill
