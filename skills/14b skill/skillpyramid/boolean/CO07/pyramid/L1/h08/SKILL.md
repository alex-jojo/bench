---
name: CO-co07-h08
description: |
  Determine ownership for test files with generated/v2/models directories using shared payments rule
---

# File Ownership Determination for Generated Test Files

## Purpose
Assign @example/payments ownership to test files in sdk/tests/ paths containing generated, v2, or models directories, using a shared payments module detection rule.

## When to Use
When evaluating file ownership for paths in `sdk/tests/` that contain `generated`, `v2`, or `models` directories at any depth.

## Inputs / Expected Context
- File path string to evaluate
- Context that the shared payments module detection rule has already been applied

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous `@example/payments` assignment]
2. If the shared rule does not apply, check if the path starts with `sdk/tests/` **and** contains any of the directories `generated`, `v2`, or `models` (at any depth). If true, assign to `@example/payments`.
3. Otherwise, evaluate other conditions or default to the fallback team.

## Verification
Confirm the path starts with `sdk/tests/` and contains at least one of `generated`, `v2`, or `models` directories, and that the shared payments rule was correctly evaluated first.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/tests/`
- Requires explicit evaluation of the shared payments rule first
- Does not override paths already matched by the shared payments rule

## Output
Team label `@example/payments` for qualifying paths
