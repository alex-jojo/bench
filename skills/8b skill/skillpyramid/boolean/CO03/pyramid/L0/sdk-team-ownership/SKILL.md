---
name: sdk-team-ownership
description: |
  Determines team ownership based on path patterns with prioritized conditions
---

# SDK Team Ownership Determination

## Purpose
Assigns the correct team to a file path based on hierarchical condition evaluation.

## When to Use
When determining team ownership for files in the SDK repository.

## Inputs / Expected Context
A file path string to evaluate.

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (condition c/d/e) → @example/core
3. If not, check if the path contains `generated`, `v2`, or `models` (condition c/d/e) → @example/sdk-tooling
4. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
5. Default to @example/core if none of the above conditions are met

## Verification
Confirm the team matches the expected ownership based on path patterns and condition precedence.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- No assumptions about filename extensions (e.g., .py) unless explicitly stated.
- Overrides for test files with model/generated directories are explicitly handled.

## Output
The team name from [@example/payments, @example/quality, @example/sdk-tooling, @example/core]
