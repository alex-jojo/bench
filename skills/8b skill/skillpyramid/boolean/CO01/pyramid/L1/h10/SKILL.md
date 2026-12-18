---
name: co-co01-h10
description: |
  Determines team ownership by prioritizing payments directories through a reusable skill, then evaluating other conditions
---

# Determine Team Ownership with Payments Priority

## Purpose
Identifies team ownership for paths by first checking if they start with `sdk/src/payments/` or `sdk/tests/payments/` using a reusable skill, then evaluating other conditions.

## When to Use
- Paths requiring team ownership determination
- When payments directories should take priority over other conditions

## Inputs / Expected Context
- File path string
- No filename extensions (f) should override conditions

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team @example/payments]
2. If not matched, check if path starts with `sdk/tests/` (condition b)
3. If not matched, check if path contains `v2` or `models` directories (conditions d/e)
4. If none match, default to `@example/core`

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` return `@example/payments`
- Ensure paths like `sdk/tests/payments/custom/codecs/test.py` also return `@example/payments`
- Validate paths like `sdk/src/orders/payments/file.py` are not matched
- Confirm paths like `sdk/tests/unit_tests.py` use condition b

## Constraints / Guardrails
- Payments directories take priority over other conditions
- Explicitly overrides conditions c/d/e for paths matching condition a
- Does not apply to paths starting with `sdk/tests/` without the `payments` directory
- Maintains original condition evaluation order with payments check first

## Output
- `@example/payments` for valid payments paths
- `@example/sdk-tooling` for test paths
- `@example/quality` for v2/models directories
- `@example/core` as default
