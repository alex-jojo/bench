---
name: CO-co02-h06
description: |
  Determines team ownership for test files under `sdk/tests/` directories using shared payments logic.
---

# CO-co02-h06: Test File Team Determination

## Purpose
Delegates team ownership determination for test files under `sdk/tests/` directories using a shared payments logic skill.

## When to Use
- When the file path starts with `sdk/tests/`
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: path starts with `sdk/tests/` | provides: team determination logic]
2. Use the output from the reuse skill to determine the team ownership.
3. Apply versioning (`v2`) and generated/models components as contextual modifiers if needed.

## Verification
- Confirm that the reuse reference correctly delegates to the payments-core-logic skill.
- Validate that the core logic properly handles team determination based on directory structure and file type.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Team ownership determined by the shared payments logic skill.
