---
name: generated-model-directory-core-assignment
description: |
  Assign paths with generated, v2, or models directories to @example/core
---

# Generated Model Directory Core Assignment

## Purpose
Assign file paths containing any directory component of `generated`, `v2`, or `models` to the `@example/core` team, overriding other conditions when these directories are present.

## When to Use
Use this rule when evaluating paths that contain the directory components `generated`, `v2`, or `models` at any depth. These directories indicate code generation or model infrastructure work that belongs to the core team.

## Inputs / Expected Context
- File path to evaluate
- Directory structure of the file path
- Presence of `generated`, `v2`, or `models` directories at any depth

## Workflow
1. Check if any directory component in the path is `generated`, `v2`, or `models` at any depth.
2. If any of these directories are found, assign the file to `@example/core`.
3. If none of these directories are found, proceed with additional checks:
   a. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
   b. If the path starts with `sdk/tests/`, assign to `@example/quality`.
   c. If none of the above apply, default to `@example/core`.

## Verification
- Confirm that the path contains at least one of the directories `generated`, `v2`, or `models` at any depth.
- Ensure that the assignment to `@example/core` overrides other conditions like `@example/payments` or `@example/quality`.

## Constraints / Guardrails
- This rule takes precedence over other conditions when `generated`, `v2`, or `models` are present.
- Files in `sdk/src/payments/` or `sdk/tests/payments/` without these directories should follow their respective team assignments.
- Avoid using this rule for paths that do not contain any of the specified directories.

## Output
- The team assignment `@example/core` if any of the directories `generated`, `v2`, or `models` are present.
- Otherwise, follow the fallback conditions to assign to `@example/payments`, `@example/quality`, or default to `@example/core`.
