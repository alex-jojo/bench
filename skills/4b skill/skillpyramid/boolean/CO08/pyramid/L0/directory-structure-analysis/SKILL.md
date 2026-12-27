---
name: directory-structure-analysis
description: |
  Determines team ownership based on path structure conditions
---

# Directory Structure Analysis

## Purpose
Analyzes file paths to determine team ownership using a prioritized set of directory and filename conditions.

## When to Use
When evaluating file paths for team assignment based on directory structure and filename patterns.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
1. Split path into components starting from `sdk/src/` or `sdk/tests/`
2. Check conditions in order: 
   a. If directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → @example/payments
   b. If path starts with `sdk/tests/` → @example/quality
   c. If contains directory `generated` → @example/sdk-tooling
   d. If contains directory `v2` → @example/core
   e. If contains directory `models` → @example/sdk-tooling
   f. If filename ends with `.py` → @example/sdk-tooling
3. Return first matching condition's team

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
