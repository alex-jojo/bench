---
name: co-co01-h13
description: |
  Determines team ownership for file paths with priority to payments module, generated directories, and test files
---

# File Path Team Ownership Determination

## Purpose
Identifies the correct team for file paths by prioritizing payments module paths, then generated directories, and finally test files.

## When to Use
- Paths requiring team ownership determination
- When no other specific rules apply

## Inputs / Expected Context
- File path string
- No other conditions (c/d/e) or filename extensions (f) should override this rule unless specified

## Workflow
1. [reuse skill: determine-payments-ownership | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If not matched, check for generated directories (fact c)
3. If found, assign to @example/sdk-tooling
4. If not generated, check if path starts with sdk/tests/ (fact b)
5. If found, assign to @example/quality
6. If none match, default to @example/core

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` return @example/payments
- Ensure `sdk/tests/orders/v1/generated/models/dispatch.test.ts` returns @example/sdk-tooling
- Verify `sdk/tests/unit_tests/file.py` returns @example/quality
- Confirm unknown paths default to @example/core

## Constraints / Guardrails
- Payments module paths (condition a) take precedence over all other conditions
- Generated directories (c) override test directories (b)
- Default behavior is @example/core unless overridden
- Must handle paths with multiple matching conditions correctly

## Output
- @example/payments for payments module paths
- @example/sdk-tooling for generated files
- @example/quality for test files
- @example/core for all other paths
