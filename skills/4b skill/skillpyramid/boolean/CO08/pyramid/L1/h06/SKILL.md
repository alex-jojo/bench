---
name: CO-co08-h06
description: |
  Determines team ownership by delegating to directory-structure-analysis for path evaluation
---

# Directory Structure Analysis for Team Assignment

## Purpose
Delegates file path analysis to a specialized skill to determine team ownership based on directory structure rules.

## When to Use
When evaluating file paths for team assignment using prioritized directory and filename conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: analyzing file paths | provides: team assignment based on directory structure]
- The skill evaluates the path against conditions a (payments directory), b (sdk/tests/), c (generated), d (v2), e (models), and f (filename ends with .py) in strict order.
- The first matching condition determines the team: @example/payments, @example/quality, @example/sdk-tooling, or @example/core.

## Verification
- Test paths like `sdk/src/payments/...` → @example/payments
- Test `sdk/tests/payments/...` → @example/quality
- Test `sdk/src/orders/v2/...` → @example/core
- Test `sdk/src/orders/generated/...` → @example/sdk-tooling
- Test `sdk/src/orders/models/...` → @example/sdk-tooling
- Test `.py` files in non-special directories → @example/sdk-tooling

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Filename checks (f) only apply if no earlier conditions are met
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`
- `generated`, `v2`, and `models` can appear at any depth

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
