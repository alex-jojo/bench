---
name: CO-co09-h07
description: |
  Uses path-based-team-assignment to determine the correct team for file paths following prioritized directory and filename rules.
---

# CO-co09-h07: Team Assignment by File Path

## Purpose
Assigns files to teams based on their path structure using a prioritized set of directory and filename rules.

## When to Use
- When determining team ownership for file paths
- For codebase organization and team assignment logic
- When implementing file-based team assignment

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path | provides: team assignment]

## Verification
- `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality`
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
