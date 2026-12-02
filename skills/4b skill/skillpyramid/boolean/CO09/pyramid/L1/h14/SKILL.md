---
name: CO-co09-h14
description: |
  Determines the correct team for a file path using a prioritized set of directory and filename rules, delegating to a shared team assignment skill.
---

# CO-co09-h14: File Path Team Assignment

## Purpose
Assigns files in the `sdk/tests/` directory to the `@example/quality` team based on path structure rules.

## When to Use
- When determining team ownership for test files in the `sdk/tests/` directory
- For path-based team assignment logic in test files
- When implementing file-based team assignment for quality assurance

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: path starts with sdk/tests/ | provides: team assignment]

## Verification
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/tests/...` → `@example/core`
- `sdk/tests/...` with `generated` or `models` directories → `@example/quality`
- `sdk/tests/*.py` → `@example/core`

## Constraints / Guardrails
- Delegates to the shared `path-based-team-assignment` skill for consistent rule application
- Maintains prioritization of `sdk/tests/` paths over other conditions
- No manual logic implementation needed

## Output
Team assignment for test files based on path structure, using the shared team assignment skill.
