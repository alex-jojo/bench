---
name: path-based-team-assignment
description: |
  Applies prioritized directory and filename rules to determine team ownership based on file paths
---

# Path-Based Team Assignment

## Purpose
Determines the correct team for a file path using a prioritized set of directory and filename rules.

## When to Use
- When assigning teams based on file path structure
- For path analysis in codebase organization
- When implementing file-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: team @example/core]
[reuse skill: path-based-team-assignment | when: directory after sdk/src/ or sdk/tests/ is payments | provides: team @example/payments]
[reuse skill: path-based-team-assignment | when: any directory component is generated | provides: team @example/quality]
[reuse skill: path-based-team-assignment | when: any directory component is v2 | provides: team @example/core]
[reuse skill: path-based-team-assignment | when: any directory component is models | provides: team @example/sdk-tooling]
[reuse skill: path-based-team-assignment | when: filename ends with .py | provides: team @example/core]
[reuse skill: path-based-team-assignment | when: none of the above | provides: team @example/core]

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
