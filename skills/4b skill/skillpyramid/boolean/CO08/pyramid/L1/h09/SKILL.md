---
name: CO-co08-h09
description: |
  Determines team ownership for file paths by delegating to directory-structure-analysis for structured path evaluation.
---

# CO-co08-h09: File Path Team Assignment

## Purpose
Delegates directory structure analysis to a reusable skill to determine team ownership based on path conditions.

## When to Use
When analyzing file paths to assign teams according to prioritized directory and filename rules.

## Inputs / Expected Context
- File path string
- Team assignment rules (conditions a-f)

## Workflow
[reuse skill: directory-structure-analysis | when: analyzing file path | provides: team assignment based on path structure]
The skill delegates path analysis to the external skill, which evaluates conditions in order (a > b > c > d > e > f) to determine the team.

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
