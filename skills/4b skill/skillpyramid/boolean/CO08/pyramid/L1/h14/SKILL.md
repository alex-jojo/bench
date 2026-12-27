---
name: CO-co08-h14
description: |
  Determines team ownership by delegating to directory-structure-analysis for path evaluation
---

# CO-co08-h14: File Path Team Assignment

## Purpose
Delegates directory structure analysis to a dedicated skill for consistent team assignment based on path conditions.

## When to Use
When evaluating file paths for team assignment using prioritized directory and filename conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: evaluating file path | provides: team assignment]
The skill analyzes the file path against conditions a-f in order, returning the appropriate team:
- @example/payments for payments directory (a)
- @example/quality for sdk/tests/ (b)
- @example/sdk-tooling for generated (c), v2 (d), or models (e) directories
- @example/core for v2 (d)
- @example/sdk-tooling for .py files (f)

## Verification
- Test paths like sdk/src/payments/... → @example/payments
- Test sdk/tests/payments/... → @example/payments
- Test sdk/src/orders/v2/... → @example/core
- Test sdk/src/orders/generated/... → @example/sdk-tooling
- Test sdk/src/orders/models/... → @example/sdk-tooling
- Test .py files in non-special directories → @example/sdk-tooling

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f)
- Filename checks (f) only apply if no earlier conditions are met
- payments directory must be immediately after sdk/src/ or sdk/tests/
- generated, v2, and models can appear at any depth

## Output
Team assignment based on path structure:
- @example/payments
- @example/quality
- @example/sdk-tooling
- @example/core
