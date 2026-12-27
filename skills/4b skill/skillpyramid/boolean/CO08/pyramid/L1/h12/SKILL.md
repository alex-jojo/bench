---
name: CO-co08-h12
description: |
  Determines team ownership based on path structure using directory-structure-analysis skill
---

# Directory Structure Analysis for Team Assignment

## Purpose
Analyzes file paths to determine team ownership by delegating to a shared directory structure analysis skill.

## When to Use
When evaluating file paths for team assignment based on directory structure and filename patterns.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: path evaluation | provides: team assignment]
The analysis skill evaluates the path against conditions a-f in order and returns the appropriate team.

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
