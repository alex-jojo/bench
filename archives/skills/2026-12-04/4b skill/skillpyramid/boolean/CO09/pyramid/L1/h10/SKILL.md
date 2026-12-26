---
name: CO-co09-h10
description: |
  Applies the path-based team assignment logic to determine the correct team for a file path.
---

# Path-Based Team Assignment for CO-co09-h10

## Purpose
Applies the path-based team assignment logic to determine the correct team for a file path.

## When to Use
- When assigning teams based on file path structure
- For path analysis in codebase organization
- When implementing file-based team assignment logic

## Inputs / Expected Context
- File path string
- Directory structure components
- Filename extension

## Workflow
1. [reuse skill: path-based-team-assignment | when: any directory component is "generated" | provides: team assignment based on path structure]
2. Default → team `@example/core`

## Verification
- `sdk/src/orders/v1/generated/models/dispatch.py` → `@example/sdk-tooling`
- `sdk/src/generated/...` → `@example/sdk-tooling`
- `sdk/tests/...` → `@example/core`

## Constraints / Guardrails
- Reuse reference is only used when "generated" directory is present
- Higher-priority conditions (b, a) take precedence
- Default is only used when no higher-priority conditions apply

## Output
Team assignment based on path structure using the path-based-team-assignment skill.
