---
name: CO-co09-h16
description: |
  Delegates path-based team assignment to the path-based-team-assignment skill using condition prioritization.
---

# Skill Induction: Path-Based Team Assignment

## Purpose
Delegates file path analysis to a standardized team assignment logic implementation.

## When to Use
- When determining team ownership based on file path structure
- For consistent team assignment across codebase directories
- When implementing path-based team mapping logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path for team assignment | provides: team assignment based on path structure]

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
