---
name: CO-co08-h13
description: |
  Analyzes file paths to determine team ownership using the directory-structure-analysis skill for prioritized condition evaluation.
---

# CO-co08-h13: Path-Based Team Assignment

## Purpose
Delegates directory structure analysis to the directory-structure-analysis skill to determine team ownership based on path conditions.

## When to Use
When evaluating file paths for team assignment using prioritized directory and filename conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
1. [reuse skill: directory-structure-analysis | when: path evaluation | provides: team assignment]
2. Returns the first matching condition's team based on path structure:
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
