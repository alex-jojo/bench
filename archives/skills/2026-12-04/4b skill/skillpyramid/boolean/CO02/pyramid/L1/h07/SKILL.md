---
name: CO-co02-h07
description: |
  Determines the correct team for file paths under sdk/src/payments/ or sdk/tests/payments/ by delegating to the payments-core-logic skill.
---

# File Path Team Determination

## Purpose
Delegates team determination logic to a shared core skill based on directory structure and file path components.

## When to Use
- When the file path is under `sdk/src/payments/` or `sdk/tests/payments/`
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
[reuse skill: payments-core-logic | when: path starts with sdk/src/payments/ or tests/payments/ | provides: team determination logic]

## Verification
- Confirm that the skill correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Does not handle versioning or generated/models directly; delegates to team determination logic.
- Ensures that `payments` directory checks take precedence over other conditions.
- Maintains clarity in path interpretation to avoid conflicts between conditions.

## Output
Reuse reference to the appropriate team skill based on the evaluated conditions.
