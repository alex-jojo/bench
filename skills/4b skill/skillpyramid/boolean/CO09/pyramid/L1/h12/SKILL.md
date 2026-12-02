---
name: CO-co09-h12
description: |
  Applies the path-based team assignment logic to determine the correct team for a file path.
---

# Path-Based Team Assignment for CO-co09-h12

## Purpose
Applies the shared path-based team assignment logic to determine the correct team for a file path.

## When to Use
- When assigning teams based on file path structure
- For path analysis in codebase organization
- When implementing file-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
1. [reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: applies prioritized directory and filename rules to determine team ownership based on file paths]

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
