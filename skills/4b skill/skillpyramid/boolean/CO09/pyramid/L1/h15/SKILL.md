---
name: CO-co09-h15
description: |
  Determines team assignment for file paths using prioritized directory structure rules
---

# CO-co09-h15: File Path Team Assignment

## Purpose
Assigns files to teams based on prioritized directory structure analysis

## When to Use
- When determining team ownership from file paths
- For codebase organization analysis
- When implementing path-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: evaluating file path | provides: team assignment based on path structure]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/core`
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Conditions are evaluated in strict priority order (b > a > c > d > e > f)
- `generated` directories override all except condition b
- `v2` and `models` directories are only relevant when no higher-priority conditions apply
- Default is only used when none of the conditions are met

## Output
Team assignment based on path structure and filename rules, following the prioritized condition evaluation order.
