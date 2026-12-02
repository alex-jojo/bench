---
name: CO-co02-h20
description: |
  Determines team ownership for file paths under `sdk/tests/payments/` using shared core logic.
---

# CO-co02-h20: Test Payments Team Determination

## Purpose
Delegates team ownership determination for test files in the `sdk/tests/payments/` directory using a shared core logic skill.

## When to Use
- When the file path is under `sdk/tests/payments/`
- When the directory structure includes `payments`, `v2`, `generated`, or `models`
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: path starts with sdk/tests/payments/ | provides: team determination]
2. The shared logic evaluates conditions a (payments directory), c (generated), d (v2), and e (models) to determine the team.
3. The result is used to assign the correct team ownership.

## Verification
- Confirm that the reuse reference correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
