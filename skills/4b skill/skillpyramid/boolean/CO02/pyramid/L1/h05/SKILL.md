---
name: CO-co02-h05
description: |
  Analyzes file paths to determine the appropriate team using the payments-core-logic skill for versioned and generated models.
---

# CO-co02-h05: Path Team Determination

## Purpose
Delegates path analysis to the payments-core-logic skill to determine the appropriate team based on directory structure and file type.

## When to Use
- When analyzing file paths under `sdk/src/` or `sdk/tests/`
- When versioning (`v2`) or generated/models components are present in the path
- As a lightweight wrapper for the payments-core-logic skill

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
[reuse skill: payments-core-logic | when: path analysis | provides: team determination logic]

## Verification
- Confirm that the reuse reference correctly delegates to payments-core-logic
- Validate that the skill handles versioning and generated/models components as contextual modifiers

## Constraints / Guardrails
- Does not implement path analysis logic directly
- Relies on payments-core-logic to handle condition prioritization
- Maintains clarity in delegation to avoid conflicts between conditions

## Output
- Reuse reference to payments-core-logic for team determination
