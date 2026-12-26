---
name: CO-co09-h13
description: |
  Determines the team for paths starting with `sdk/src/payments/` using prioritized path analysis rules.
---

# CO-co09-h13: Payments Path Team Assignment

## Purpose
Assign the `@example/payments` team to files in the `sdk/src/payments/` directory using prioritized path analysis rules.

## When to Use
- When identifying the team for files in `sdk/src/payments/` directory
- For path-based team assignment in codebase organization
- When implementing file-based team assignment logic for payments-related files

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with `sdk/src/payments/` | provides: team assignment based on prioritized path rules]

## Verification
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/payments/v1/generated/models/refund.py` → `@example/payments` (condition a)
- `sdk/src/payments/v2/...` → `@example/core` (condition d)
- `sdk/src/payments/models/...` → `@example/sdk-tooling` (condition e)

## Constraints / Guardrails
- Delegates to `path-based-team-assignment` for consistent condition prioritization
- Maintains strict priority order: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py` files
- Default team (`@example/core`) only applies when none of the conditions are met

## Output
Team assignment for `sdk/src/payments/` paths using the prioritized path analysis logic from `path-based-team-assignment`.
