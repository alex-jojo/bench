---
name: determine-payments-ownership
description: |
  Assigns ownership based on path patterns in the payments module, prioritizing module-specific rules over other conditions. Delegates default cases to CO-co05-h02 for consistent handling.
---

# Determine Payments Ownership

## Purpose
Assigns the correct team based on path patterns in the payments module, prioritizing module-specific rules over other conditions. Delegates unhandled cases to CO-co05-h02 for consistent default behavior.

## When to Use
When evaluating file ownership for paths in the payments module under `sdk/src/` or `sdk/tests/`, or when determining ownership for paths with `generated`, `v2`, or `models` directories.

## Inputs / Expected Context
- A file path string
- A list of team ownership rules

## Workflow
1. **Check for payments module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for tests directory**: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`.
3. **Check for generated/v2/models**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Check for .py files**: If the filename ends with `.py`, assign to `@example/core`.
5. **Default**: [reuse skill: CO-co05-h02 | when: no conditions met | provides: default team assignment]

## Verification
- Confirm paths in `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments`.
- Ensure paths starting with `sdk/tests/` (but not in payments) go to `@example/quality`.
- Validate that `generated`, `v2`, or `models` directories correctly map to `@example/sdk-tooling`.
- Check `.py` files are assigned to `@example/core`.

## Constraints / Guardrails
- Prioritizes payments module rules over tests or generated directories.
- Ensures `.py` files are always assigned to `@example/core` unless overridden by higher-priority conditions.
- Delegates unhandled paths to CO-co05-h02 for consistent default behavior.

## Output
- Team ownership label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`)
