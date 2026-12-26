---
name: CO-co07-h06
description: |
  Determine team ownership for paths starting with `sdk/tests/` after applying the `payments` module override rule
---

# SDK Tests Path to Quality Team Mapping

## Purpose
Assign ownership to @example/quality for test files not in the `payments` module under `sdk/tests/`

## When to Use
When evaluating file ownership for paths starting with `sdk/tests/` but not in the `payments` subdirectory

## Inputs / Expected Context
- File path string to evaluate
- The `sdk-path-to-payments-team` skill must be available for initial evaluation

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path evaluation | provides: payments module team assignment]
2. If the shared skill returns a team, use that result
3. If no team is returned, check if the path starts with `sdk/tests/`
4. For paths matching `sdk/tests/` but not `sdk/tests/payments/`, assign team `@example/quality`

## Verification
Confirm that:
- Paths in `sdk/tests/payments/` are handled by the shared skill
- Other `sdk/tests/` paths correctly map to `@example/quality`
- No conflicting conditions are evaluated

## Constraints / Guardrails
- Only applies when the shared payments module rule does not match
- Does not consider generated files, versioned directories, or model files
- Explicitly excludes `sdk/tests/payments/` from this rule

## Output
Team label `@example/quality` for qualifying non-payments test paths
