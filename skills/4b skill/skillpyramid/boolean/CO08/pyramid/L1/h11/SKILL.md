---
name: CO-co08-h11
description: |
  Determines team ownership by delegating path analysis to a dedicated directory structure evaluator.
---

# CO-co08-h11: Path-Based Team Assignment

## Purpose
Delegates directory structure analysis to a specialized skill for consistent team assignment based on file path patterns.

## When to Use
When evaluating file paths for team assignment following strict condition precedence rules.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: path is provided | provides: team assignment based on conditions]
[reuse skill: directory-structure-analysis | when: path is provided | provides: team assignment based on conditions]

## Verification
- Test paths like `sdk/src/payments/...` → @example/payments
- Test `sdk/tests/payments/...` → @example/payments
- Test `sdk/src/orders/v2/...` → @example/core
- Test `sdk/src/orders/generated/...` → @example/sdk-tooling
- Test `sdk/src/orders/models/...` → @example/sdk-tooling
- Test `.py` files in non-special directories → @example/sdk-tooling

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Filename checks (f) only apply if no earlier conditions are met
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`
- `generated`, `v2`, and `models` can appear at any depth
- Delegates to external skill for consistent implementation

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
