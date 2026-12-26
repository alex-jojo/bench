---
name: CO-co11-h18
description: |
  Determines team ownership based on directory structure, prioritizing `payments` after `sdk/src/` or `sdk/tests/` before checking other conditions.
---

# CO-co11-h18: Team Assignment by Directory Structure

## Purpose
Assigns team ownership based on directory structure rules, prioritizing `payments` after `sdk/src/` or `sdk/tests/` before evaluating other conditions.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Paths containing `generated`, `v2`, or `models` directories
- Default fallback to `@example/core` when no conditions are met

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `generated`, `v2`, or `models` components

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team ownership for `@example/payments`]
2. If no match, check if any directory component is `generated` → assign `@example/sdk-tooling`.
3. If no match, check if any directory component is `v2` → assign `@example/core`.
4. If no match, check if any directory component is `models` → assign `@example/core`.
5. Default to `@example/core` if none of the above conditions are met.

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/` for `@example/payments`.
- Ensure `generated`, `v2`, or `models` are checked in order of priority.
- Validate fallback to `@example/core` when no conditions are satisfied.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.
- Prioritizes `payments` over `generated`, `v2`, or `models` in condition evaluation.

## Output
`@example/payments` if path starts with `sdk/src/payments/` or `sdk/tests/payments/`, otherwise `@example/sdk-tooling`, `@example/core`, or `@example/core` based on directory components.
