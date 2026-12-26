---
name: CO-co02-h12
description: |
  Evaluates file paths under sdk/src/ or sdk/tests/ directories using the payments-core-logic skill for team determination.
---

# CO-co02-h12: Path Evaluation for Payments Module

## Purpose
Delegates file path analysis to the payments-core-logic skill to determine the appropriate team based on directory structure and file type.

## When to Use
- When evaluating file paths under `sdk/src/` or `sdk/tests/` directories
- For files with `v2`, `generated/models`, or other versioning/model components
- As a reusable component for path-based team determination

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: file path under sdk/src/ or sdk/tests/ | provides: team determination logic]
2. The payments-core-logic skill evaluates the path using its defined conditions (a, b, c, d, e) and returns the appropriate team label.
3. The result from payments-core-logic is used to determine the final team assignment.

## Verification
- Confirm that the payments-core-logic skill correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Does not handle versioning or generated/models directly; delegates to team determination logic.
- Ensures that `payments` directory checks (condition a) take precedence over other conditions.
- Maintains clarity in path interpretation to avoid conflicts between conditions.

## Output
- Team label determined by payments-core-logic based on the evaluated path structure.
