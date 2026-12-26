---
name: CO-co02-h04
description: |
  Determines team ownership for file paths containing `generated` directories, delegating to payments-core-logic for core logic.
---

# File Path Team Determination (Generated Directories)

## Purpose
Delegates team determination for file paths containing `generated` directories, leveraging the payments-core-logic skill for core logic.

## When to Use
- When the file path includes `generated` in its directory structure
- As a specialized case for paths requiring generated component handling

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `generated` or other contextual modifiers

## Workflow
1. [reuse skill: payments-core-logic | when: contains generated directory | provides: payments module team determination]
2. Use the output from payments-core-logic to determine the team.

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure.
- Validate that generated components are handled as contextual modifiers through the core logic.

## Constraints / Guardrails
- Does not implement versioning or generated/models logic directly
- Relies on payments-core-logic to handle all conditions (a, c, d, e)
- Maintains clarity in path interpretation to avoid conflicts between conditions

## Output
- Team ownership determined by payments-core-logic based on file path analysis
