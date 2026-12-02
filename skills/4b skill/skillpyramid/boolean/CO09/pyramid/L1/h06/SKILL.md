---
name: co-co09-h06
description: |
  Uses the path-based-team-assignment skill to determine team ownership based on file path structure
---

# CO-co09-h06

## Purpose
Determines the correct team for a file path using a prioritized set of directory and filename rules through delegation to the path-based-team-assignment skill.

## When to Use
- When assigning teams based on file path structure
- For path analysis in codebase organization
- When implementing file-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
1. [reuse skill: path-based-team-assignment | when: file path analysis | provides: team assignment based on path structure]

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
