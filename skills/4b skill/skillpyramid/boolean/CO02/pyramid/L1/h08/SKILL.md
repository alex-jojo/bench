---
name: CO-co02-h08
description: |
  Determines the team for file paths under `sdk/tests/` directories using a shared payments logic skill.
---

# CO-co02-h08: Tests Team Determination

## Purpose
Delegates team assignment for test files under `sdk/tests/` directories using a shared payments logic skill.

## When to Use
- When evaluating team ownership for files in `sdk/tests/` directories
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the path starts with `sdk/tests/` (condition b).
   [reuse skill: payments-core-logic | when: path starts with sdk/tests/ | provides: team determination logic]
2. The shared skill handles versioning (`v2`), generated/models, and directory structure analysis.
3. The shared skill returns the appropriate team based on its conditions.

## Verification
- Confirm that the reuse reference correctly delegates to `payments-core-logic` for `sdk/tests/` paths.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
