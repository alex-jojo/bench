---
name: payments-core-logic
description: |
  Core logic for handling payments module operations under sdk/src/ or sdk/tests/ directories, with versioning and generated/models components.
---

# Payments Core Logic

## Purpose
Provides the foundational operations for the payments module, including versioning, model handling, and directory-based team determination.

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
- Reuse reference to the appropriate team skill based on the evaluated conditions.
