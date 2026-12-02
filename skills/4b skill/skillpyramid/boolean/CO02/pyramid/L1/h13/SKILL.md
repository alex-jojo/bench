---
name: CO-co02-h13
description: |
  Determines the team for paths starting with `sdk/src/payments/` by delegating to core payments logic
---

# CO-co02-h13: Payments Module Team Determination

## Purpose
Delegates team determination for payments module paths to a shared core logic skill

## When to Use
- When the file path starts with `sdk/src/payments/`
- When versioning (`v2`) or generated/models components are present
- As a lightweight wrapper for core payments logic

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments`, `v2`, `generated`, or `models`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. [reuse skill: payments-core-logic | when: payments directory detected | provides: team determination logic]
3. The core logic handles versioning (`v2`), generated/models, and fallback to `@example/core`

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type
- Validate that versioning and generated/models components are handled as contextual modifiers

## Constraints / Guardrails
- Does not implement team determination logic directly
- Ensures `payments` directory checks (condition a) take precedence over other conditions
- Maintains clarity in path interpretation to avoid conflicts between conditions

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions
