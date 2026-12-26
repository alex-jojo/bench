---
name: CO-co02-h16
description: |
  Determines the team for files under `sdk/src/` or `sdk/tests/` directories based on directory structure and generated components.
---

# File Team Determination for SDK Paths

## Purpose
Identifies the correct team for a file path under `sdk/src/` or `sdk/tests/` by delegating to a core logic skill.

## When to Use
- When evaluating file paths under `sdk/src/` or `sdk/tests/`
- When the path contains `generated`, `v2`, or `models` directories
- As a reusable component for team determination

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `generated`, `v2`, `models`, or `payments`
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. [reuse skill: payments-core-logic | when: file path under `sdk/src/` or `sdk/tests/` | provides: team determination logic]
2. The core logic evaluates conditions in order:
   - Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
   - If condition a is true, delegate to `@example/payments`
   - If condition a is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) in the path
   - Use the first true condition to determine the team:
     - `generated` → `@example/sdk-tooling`
     - `v2` → `@example/core`
     - `models` → `@example/core`
   - Default to `@example/core` if no conditions are met

## Verification
- Confirm that the core logic correctly delegates to the appropriate team based on directory structure and file type.
- Validate that versioning and generated/models components are handled as contextual modifiers.

## Constraints / Guardrails
- Do not handle versioning or generated/models directly; delegate to team determination logic.
- Ensure that `payments` directory checks (condition a) take precedence over other conditions.
- Maintain clarity in path interpretation to avoid conflicts between conditions.

## Output
- Reuse reference to the appropriate team skill based on the evaluated conditions.
