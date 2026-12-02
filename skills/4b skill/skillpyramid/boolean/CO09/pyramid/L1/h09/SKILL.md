---
name: CO-co09-h09
description: |
  Delegates path-based team assignment logic to the shared skill for consistent team determination
---

# CO-co09-h09: Path-Based Team Assignment Delegate

## Purpose
Delegates file path analysis to a shared atomic skill for consistent team assignment decisions.

## When to Use
- When implementing path-based team assignment logic
- For file path analysis in codebase organization
- When requiring consistent team determination across skills

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
1. [reuse skill: path-based-team-assignment | when: default | provides: team assignment logic]
2. Check if path starts with `sdk/tests/` (condition b) → team `@example/core`
3. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → team `@example/payments`
4. Check if any directory component is `generated` (condition c) → team `@example/quality`
5. Check if any directory component is `v2` (condition d) → team `@example/core`
6. Check if any directory component is `models` (condition e) → team `@example/sdk-tooling`
7. Check if filename ends with `.py` (condition f) → team `@example/core`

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
Team assignment based on path structure and filename rules, leveraging the shared atomic skill for consistent logic application
