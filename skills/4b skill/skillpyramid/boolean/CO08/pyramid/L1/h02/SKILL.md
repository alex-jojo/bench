---
name: CO-co08-h02
description: |
  Analyzes file paths using a shared directory structure analysis skill to determine team ownership
---

# File Path Team Analyzer

## Purpose
Delegates directory structure analysis to a shared capability for consistent team assignment

## When to Use
When evaluating file paths for team assignment based on directory structure and filename patterns

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
1. Split path into components starting from `sdk/src/` or `sdk/tests/`
2. [reuse skill: directory-structure-analysis | when: evaluating file path | provides: team assignment based on path structure]
3. Return team assignment from shared analysis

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
