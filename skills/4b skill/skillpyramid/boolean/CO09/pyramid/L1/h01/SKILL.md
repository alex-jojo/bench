---
name: CO-co09-h01
description: |
  Assigns team based on file path structure using a shared path analysis skill
---

# CO-co09-h01: Path-Based Team Assignment

## Purpose
Delegates file path analysis to a shared team assignment skill for consistent team determination.

## When to Use
- When determining team ownership based on file path structure
- For path-based team assignment logic
- When implementing file-based team assignment in codebase organization

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path | provides: team assignment based on path structure]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/core`
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Delegates to shared skill for consistent path analysis
- Maintains condition prioritization order (b > a > c > d > e > f)
- Preserves original verification examples and edge case handling

## Output
Team assignment based on path structure and filename rules, leveraging shared path analysis logic
