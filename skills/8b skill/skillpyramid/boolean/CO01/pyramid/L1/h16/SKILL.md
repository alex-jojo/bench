---
name: co-co01-h16
description: |
  Determines team ownership by delegating payments module checks to a reusable skill, then applying other conditions.
---

# CO-co01-h16: Path Ownership Determination

## Purpose
Identifies team ownership for file paths by delegating payments module checks to a reusable skill, then applying other conditions for fallback logic.

## When to Use
- Paths requiring team ownership determination
- When no other conditions (generated, v2, models) apply

## Inputs / Expected Context
- File path string
- No conflicting conditions (c/d/e) or filename extensions (f) should override this rule

## Workflow
1. Split the path by `/`
2. [reuse skill: determine-payments-ownership | when: condition a | provides: maps to @example/payments]
3. If condition a is not met, check if path starts with `sdk/tests/` (condition b)
4. If condition b is not met, check if (c OR d OR e) AND f
5. If none of the above, default to `@example/core`

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` return `@example/payments`
- Ensure paths like `sdk/src/orders/payments/file.py` are not matched
- Validate default behavior for paths like `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`

## Constraints / Guardrails
- Only valid for paths within the SDK directory structure
- Explicitly overrides conditions c/d/e when condition a is met
- Maintains default behavior for paths not matching any specific conditions

## Output
- `@example/payments` for payments module paths
- `@example/quality` for tests paths
- `@example/sdk-tooling` for generated/v2/models paths
- `@example/core` for all other paths
