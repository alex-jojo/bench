---
name: CO-co02-h14
description: |
  Determines team ownership for file paths under `sdk/src/payments/` or `sdk/tests/payments/` by delegating to a shared core logic skill.
---

# CO-co02-h14: Team Ownership Determination

## Purpose
Delegates team ownership determination for payment-related files under `sdk/src/payments/` or `sdk/tests/payments/` to a shared core logic skill.

## When to Use
- When the file path is under `sdk/src/payments/` or `sdk/tests/payments/`
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: file path under sdk/src/payments/ or sdk/tests/payments/ | provides: team determination based on conditions a, b, c/d/e]

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
