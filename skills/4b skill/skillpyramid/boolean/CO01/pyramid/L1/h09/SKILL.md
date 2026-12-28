---
name: CO-co01-h09
description: |
  Determines team ownership for paths starting with `sdk/tests/` using the file path analysis skill.
---

# CO-co01-h09: Team Assignment for Test Paths

## Purpose
Determine team ownership for file paths starting with `sdk/tests/` by delegating to the file path analysis skill.

## When to Use
When analyzing file paths that begin with `sdk/tests/` to assign the correct team.

## Inputs / Expected Context
- A file path string to analyze.

## Workflow
1. [reuse skill: file-path-team-determination | when: path starts with `sdk/tests/` | provides: team ownership analysis]
2. The shared skill evaluates the path against all conditions in order and returns the correct team.

## Verification
- Test with paths like `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` to confirm team assignment.
- Ensure the shared skill's conditions are applied in the correct sequence.

## Constraints / Guardrails
- The reuse reference only applies when the path starts with `sdk/tests/`.
- No modifications to the shared skill's logic are made.
- The shared skill's default team (`@example/core`) applies if no conditions are met.

## Output
The team ownership determined by the file path analysis skill.
