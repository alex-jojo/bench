---
name: CO-co07-h20
description: |
  Provisional Skill for File Ownership Determination with Payments Override
---

# Provisional Skill for File Ownership Determination with Payments Override

## Purpose
Determine file ownership labels with explicit priority to payments module paths, using a reusable atomic rule for `sdk/src/payments`/`sdk/tests/payments` paths.

## When to Use
When evaluating file ownership for paths under `sdk/tests/` with potential `v2`/`models` subdirectories, after checking for payments module override.

## Inputs / Expected Context
- File path string to evaluate
- Contextual awareness of `sdk-path-to-payments-team` rule for payments module priority

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous @example/payments assignment]
2. If the above returns true, assign `@example/payments` and stop evaluation
3. If false, check if path starts with `sdk/tests/` and contains `v2` or `models` (at any depth)
4. If true, assign `@example/core`
5. Otherwise, use default `@example/quality`

## Verification
Confirm:
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are correctly labeled `@example/payments`
- Paths matching `sdk/tests/` + `v2`/`models` are labeled `@example/core`
- All other paths fall back to `@example/quality`

## Constraints / Guardrails
- Payments module check takes precedence over all other conditions
- `v2`/`models` rule applies only after payments override is explicitly excluded
- Maintains original exception handling for non-payments test files

## Output
Team label based on priority rule: `@example/payments` > `@example/core` > `@example/quality`
