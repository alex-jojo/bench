---
name: sdk-team-ownership-rules
description: |
  Determines the team ownership for SDK paths based on directory structure and filename.
---

# SDK Team Ownership Rules

## Purpose
Assigns the correct team to SDK paths based on predefined directory and filename patterns.

## When to Use
- When determining ownership for paths in `sdk/src/` or `sdk/tests/`
- For paths containing specific directory components like `generated`, `v2`, or `models`
- When no explicit ownership rules apply

## Inputs / Expected Context
- File path relative to the SDK root
- Directory structure and filename components

## Workflow
1. **Check for payments directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for tests prefix**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check for tooling directories**: If the path contains `generated`, `v2`, or `models` directories, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/quality`.

## Verification
- Confirm that paths under `sdk/src/payments/` or `sdk/tests/payments/` are labeled `@example/payments`.
- Ensure paths starting with `sdk/tests/` are labeled `@example/quality`.
- Validate that paths with `generated`, `v2`, or `models` directories are assigned `@example/sdk-tooling`.
- Default to `@example/quality` for all other paths.

## Constraints / Guardrails
- Conditions are evaluated in strict order: payments directory > tests prefix > tooling directories > default.
- Filename extensions (e.g., `.py`, `.ts`) do not influence ownership.
- Nested directories must be evaluated for all conditions.

## Output
- Team ownership label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/quality` (default).
