---
name: CO-co02-h09
description: |
  Determines the team for files under `sdk/src/payments/` or `sdk/tests/payments/` directories by delegating to shared core logic.
---

# CO-co02-h09: Payments Path Team Determination

## Purpose
Delegates team determination for payments-related files under `sdk/src/payments/` or `sdk/tests/payments/` directories using a shared core logic skill.

## When to Use
- When the file path is under `sdk/src/payments/` or `sdk/tests/payments/`
- When versioning (`v2`) or generated/models components are present in the path

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: file under sdk/src/payments/ or sdk/tests/payments/ | provides: team determination via directory structure analysis]
2. The shared logic handles versioning (`v2`), generated/models components, and directory-based team assignment.

## Verification
- Confirm that the reuse reference correctly delegates to the shared core logic.
- Validate that team determination follows the defined conditions (a, c, d, e) in order.

## Constraints / Guardrails
- Does not handle versioning or generated/models directly; delegates to team determination logic.
- Ensures `payments` directory checks (condition a) take precedence over other conditions.
- Maintains clarity in path interpretation to avoid conflicts between conditions.

## Output
Reuse reference to `payments-core-logic` for team determination based on directory structure and file type.
