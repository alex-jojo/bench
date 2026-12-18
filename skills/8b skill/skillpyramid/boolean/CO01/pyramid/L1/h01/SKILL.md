---
name: co-co01-h01
description: |
  Determines team ownership by applying the payments-specific ownership rule via reuse, then evaluating other conditions
---

# CO-co01-h01: Team Ownership Determination

## Purpose
Identifies the owning team for file paths by first applying the payments-specific ownership rule via reuse, then evaluating other conditions.

## When to Use
- When determining team ownership for file paths
- When the path may match the payments module pattern

## Inputs / Expected Context
- File path string
- No prior team determination

## Workflow
1. [reuse skill: determine-payments-ownership | when: path matches sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If the above rule applies, return the result
3. If no match, check if the path starts with `sdk/tests/` (condition b)
4. If condition b is met, return `@example/quality`
5. If no match, check for directories named `generated`, `v2`, or `models` (conditions c/d/e)
6. If any of these directories exist, return `@example/sdk-tooling`
7. If none apply, use the default team `@example/core`

## Verification
- Confirm paths like `sdk/src/payments/v2/models/file.py` return `@example/payments`
- Ensure `sdk/tests/payments/test.py` returns `@example/payments`
- Validate `sdk/tests/unit_tests.py` returns `@example/quality`
- Confirm `sdk/src/generated/models/file.py` returns `@example/sdk-tooling`
- Ensure unknown paths default to `@example/core`

## Constraints / Guardrails
- Only applies to paths within the SDK directory structure
- Payments ownership rule takes precedence over all other conditions
- Does not handle paths outside the `sdk/` root directory
- Explicitly avoids assuming directory names override module-based ownership

## Output
- `@example/payments` for payments module paths
- `@example/quality` for test paths
- `@example/sdk-tooling` for generated/v2/models paths
- `@example/core` for unknown paths
