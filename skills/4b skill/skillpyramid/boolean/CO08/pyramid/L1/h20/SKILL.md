---
name: CO-co08-h20
description: |
  Determines team ownership by delegating directory structure analysis to a specialized skill
---

# CO-co08-h20: Directory Structure Team Assignment

## Purpose
Delegates file path analysis to a dedicated skill for consistent team assignment based on directory structure conditions.

## When to Use
When evaluating file paths for team assignment using prioritized directory and filename conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: evaluate path for team assignment | provides: determine team based on path structure]
1. Analyze path components using the specialized skill's conditions
2. Return first matching condition's team assignment
3. Apply priority rules: a > b > c > d > e > f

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

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
