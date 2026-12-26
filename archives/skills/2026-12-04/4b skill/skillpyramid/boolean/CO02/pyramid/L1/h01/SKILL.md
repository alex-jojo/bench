---
name: CO-co02-h01
description: |
  Determines the team for files under `sdk/src/payments/` or `sdk/tests/payments/` directories with versioning or model components, delegating to core logic for team resolution.
---

# CO-co02-h01: Payments Team Determination

## Purpose
Delegates team determination for files in the payments module directory structure, using a shared core logic skill for consistent resolution.

## When to Use
- When the file path is under `sdk/src/payments/` or `sdk/tests/payments/`
- When versioning (`v2`) or generated/models components are present in the path
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If condition a is true, delegate to `@example/payments`.
3. If condition a is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) in the path.
4. Use the first true condition to determine the team:
   - `generated` → `@example/sdk-tooling`
   - `v2` → `@example/core`
   - `models` → `@example/core`
5. Default to `@example/core` if no conditions are met.

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
[reuse skill: payments-core-logic | when: file path under sdk/src/payments/ or sdk/tests/payments/ with v2 or models | provides: team determination based on directory structure and file type]
