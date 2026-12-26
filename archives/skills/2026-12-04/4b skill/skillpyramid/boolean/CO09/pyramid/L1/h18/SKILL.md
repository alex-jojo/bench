---
name: CO-co09-h18
description: |
  Assigns files in the sdk/tests/payments/ directory to the @example/payments team using standardized path analysis rules.
---

# CO-co09-h18: Path-Based Team Assignment for Tests

## Purpose
Assigns files in the sdk/tests/payments/ directory to the @example/payments team using standardized path analysis rules.

## When to Use
- When determining team ownership for test files in the payments directory
- For path-based team assignment in test codebases
- When implementing test file organization logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: path analysis | provides: team assignment]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/core`
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Prioritizes condition a (payments directory) when path starts with sdk/tests/
- Follows strict condition evaluation order (b > a > c > d > e > f)
- Default is only used when none of the conditions are met

## Output
Team assignment based on path structure and filename rules, following the prioritized condition evaluation order.
