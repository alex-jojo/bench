---
name: CO-co08-h19
description: |
  Uses directory-structure-analysis to determine team ownership based on file path conditions.
---

# CO-co08-h19: File Path Team Assignment

## Purpose
Determine the correct team for a file path by delegating to a shared directory structure analysis skill.

## When to Use
When assigning teams to files based on their path structure according to prioritized conditions.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: evaluating file path | provides: team assignment based on path structure]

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
