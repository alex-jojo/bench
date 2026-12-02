---
name: CO-co09-h17
description: |
  Determines the correct team for a file path by delegating to a shared path analysis skill
---

# CO-co09-h17: Path-Based Team Assignment

## Purpose
Delegates file path analysis to a shared skill for consistent team assignment based on directory structure rules.

## When to Use
- When determining teams from file paths
- For codebase organization analysis
- When implementing path-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
[reuse skill: path-based-team-assignment | when: analyzing file path | provides: team assignment based on directory structure]

## Verification
- `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` → `@example/sdk-tooling`
- `sdk/tests/payments/...` → `@example/payments`
- `sdk/src/generated/...` → `@example/quality`
- `sdk/src/v2/...` → `@example/core`
- `sdk/src/models/...` → `@example/sdk-tooling`
- `sdk/src/*.py` → `@example/core`

## Constraints / Guardrails
- Delegates to shared skill for consistent logic
- Maintains prioritized condition evaluation order
- Preserves original verification examples
- Does not reimplement path analysis logic

## Output
Team assignment based on path structure and filename rules, using shared path analysis capability
