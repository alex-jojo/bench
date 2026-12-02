---
name: CO-co09-h08
description: |
  Assigns team based on file path structure using shared path analysis logic
---

# CO-co09-h08: Path-Based Team Assignment

## Purpose
Delegates file path analysis to a shared team assignment skill for consistent team mapping

## When to Use
- When determining team ownership based on file path structure
- For path-based team assignment in codebase organization
- When implementing file-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path structure | provides: team assignment based on path rules]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/core`
- `sdk/src/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Delegates to centralized path analysis skill
- Maintains condition prioritization order (b > a > c > d > e > f)
- Follows existing condition evaluation logic
- Default team remains `@example/core` when no conditions apply

## Output
Team assignment based on path structure and filename rules, using shared analysis logic
