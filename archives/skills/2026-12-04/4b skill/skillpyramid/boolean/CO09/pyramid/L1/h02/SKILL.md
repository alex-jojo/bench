---
name: CO-co09-h02
description: |
  Determines team assignment based on file path structure using shared path analysis logic
---

# Path-Based Team Assignment

## Purpose
Assigns files to teams based on their path structure using a shared atomic capability for path analysis.

## When to Use
- When determining team ownership from file paths
- For codebase organization and file categorization
- When implementing path-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file paths | provides: team assignment based on path structure]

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
