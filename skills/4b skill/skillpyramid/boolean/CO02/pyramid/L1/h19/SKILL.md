---
name: CO-co02-h19
description: |
  Determines the team for a file path by delegating to the payments-core-logic skill for core logic handling.
---

# File Path Team Determination

## Purpose
Delegates team determination logic to a reusable core skill for consistent path interpretation across payment-related files.

## When to Use
- When analyzing file paths under `sdk/src/` or `sdk/tests/` directories
- When versioning (`v2`) or generated/models components are present in the path
- For files with `.py` or `.ts` extensions

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. [reuse skill: payments-core-logic | when: file path under sdk/src/ or sdk/tests/ | provides: team determination logic]
3. The core skill evaluates conditions c (generated), d (v2), and e (models) in order and returns the appropriate team.

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
