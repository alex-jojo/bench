---
name: CO-co02-h11
description: |
  Determines team ownership for paths under `sdk/src/payments/` or `sdk/tests/payments/` directories, delegating to `payments-core-logic` for condition-based team mapping.
---

# CO-co02-h11: Path Team Determination

## Purpose
Delegates team ownership determination for paths under `sdk/src/payments/` or `sdk/tests/payments/` directories, using `payments-core-logic` to handle condition-based team mapping.

## When to Use
- When resolving team ownership for files in `sdk/src/payments/` or `sdk/tests/payments/` directories
- When path structure includes `v2`, `generated`, or `models` components
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. [reuse skill: payments-core-logic | when: path under payments directories | provides: team determination logic]
3. Use the output of `payments-core-logic` to determine the team ownership.

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Team ownership determined via `payments-core-logic` based on path structure and conditions.
