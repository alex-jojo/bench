---
name: CO-co08-h18
description: |
  Determines team ownership for file paths using directory structure analysis and reuse of directory-structure-analysis skill
---

# CO-co08-h18: File Path Team Assignment

## Purpose
Uses directory structure analysis to determine team ownership for file paths, delegating to a shared analysis skill for condition evaluation.

## When to Use
When assigning teams to files based on directory structure and filename patterns following condition precedence rules.

## Inputs / Expected Context
- File path string
- Directory structure analysis skill (directory-structure-analysis)

## Workflow
1. Split file path into components starting from `sdk/src/` or `sdk/tests/`
2. [reuse skill: directory-structure-analysis | when: evaluating path structure | provides: team assignment via condition precedence]
3. Return the team based on first matching condition:
   a. If directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → @example/payments
   b. If path starts with `sdk/tests/` → @example/quality
   c. If contains directory `generated` → @example/sdk-tooling
   d. If contains directory `v2` → @example/core
   e. If contains directory `models` → @example/sdk-tooling
   f. If filename ends with `.py` → @example/sdk-tooling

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
