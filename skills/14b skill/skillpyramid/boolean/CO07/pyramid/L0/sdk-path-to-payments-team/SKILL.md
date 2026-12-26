---
name: sdk-path-to-payments-team
description: |
  Map paths starting with `sdk/src/payments/` or `sdk/tests/payments/` to @example/payments
---

# SDK Path to Payments Team Mapping

## Purpose
Determine the owning team for files in the `payments` module under `sdk/src/` or `sdk/tests/` paths, overriding other conditions.

## When to Use
When evaluating file ownership for paths that start with `sdk/src/payments/` or `sdk/tests/payments/`.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
2. If true, assign the team `@example/payments` unconditionally
3. Ignore any other directory components (e.g., `generated`, `v2`, `models`) or filename patterns (e.g., `.py`)
[reuse skill: sdk-path-to-payments-team | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team assignment for payments module]

## Verification
Confirm the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and that no other conditions are evaluated.

## Constraints / Guardrails
- This rule applies only when `payments` is the immediate directory after `sdk/src/` or `sdk/tests/`
- Does not consider generated files, versioned directories, or model files in this context
- Overrides all other potential team assignments for these paths

## Output
Team label `@example/payments` for qualifying paths
