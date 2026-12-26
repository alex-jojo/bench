---
name: CO-co02-h18
description: |
  Determines the team for test files under `sdk/tests/` directories using a shared core logic skill.
---

# CO-co02-h18: Test File Team Determination

## Purpose
Delegates team determination for test files under `sdk/tests/` directories using a shared core logic skill.

## When to Use
- When the file path is under `sdk/tests/`
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
[reuse skill: payments-core-logic | when: file path under sdk/tests/ | provides: team determination logic]

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
