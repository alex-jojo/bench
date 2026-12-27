---
name: CO-co08-h17
description: |
  Determines team ownership based on path structure using directory analysis
---

# File Path Team Assignment

## Purpose
Analyzes file paths to determine team ownership using a prioritized set of directory and filename conditions.

## When to Use
When evaluating file paths for team assignment based on directory structure and filename patterns.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
1. Split path into components starting from `sdk/src/` or `sdk/tests/`
2. [reuse skill: directory-structure-analysis | when: evaluating path | provides: team assignment]
3. Return the team assigned by the reuse skill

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
