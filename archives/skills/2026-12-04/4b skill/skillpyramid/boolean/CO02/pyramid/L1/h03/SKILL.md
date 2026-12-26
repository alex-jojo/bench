---
name: CO-co02-h03
description: |
  Determines the correct team for file paths under sdk/src/ or sdk/tests/ directories using a reusable payments core logic skill.
---

# CO-co02-h03: File Path Team Determination

## Purpose
Delegates team determination logic to a reusable payments core skill for file paths under sdk/src/ or sdk/tests/ directories.

## When to Use
- When evaluating file paths for team assignment
- When the path contains payments, v2, generated, or models components
- As a reusable component for delegating team determination logic

## Inputs / Expected Context
- File path relative to sdk/src/ or sdk/tests/
- Directory structure containing payments, v2, generated, or models
- Filename extension (e.g., .py, .ts)

## Workflow
1. [reuse skill: payments-core-logic | when: file path under sdk/src/ or sdk/tests/ | provides: payments module team determination logic]
2. Use the returned team assignment from the core logic skill
3. Apply any additional context-specific rules if needed

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type
- Validate that versioning and generated/models components are handled as contextual modifiers

## Constraints / Guardrails
- Delegates to the core logic skill for all path evaluations
- Maintains clarity in path interpretation to avoid conflicts between conditions
- Preserves the original team determination logic from the core skill

## Output
- Team assignment from the core logic skill (e.g., @example/payments, @example/core, etc.)
