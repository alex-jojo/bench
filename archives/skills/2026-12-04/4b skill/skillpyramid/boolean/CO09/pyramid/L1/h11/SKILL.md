---
name: CO-co09-h11
description: |
  Determines team assignment based on file path structure using prioritized conditions
---

# Path-Based Team Assignment

## Purpose
Assign files to teams based on directory structure and filename rules using a standardized logic.

## When to Use
- When implementing file-based team assignment logic
- For path analysis in codebase organization
- When verifying team assignments for test files

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path | provides: team assignment]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/quality`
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
