---
name: path-to-team-assignment-rules
description: |
  Determine the owning team based on file path structure and conditions.
---

# Path-to-Team Assignment Rules

## Purpose
Assign a file path to the correct team based on hierarchical conditions involving directory structure, file type, and priority rules.

## When to Use
When determining the team ownership of a file path in the `sdk` directory, especially when multiple conditions could apply.

## Inputs / Expected Context
- File path (e.g., `sdk/src/payments/v2/generated/models/refund.py`)
- Presence of directory components like `generated`, `v2`, `models`, `payments`
- File extension (e.g., `.py`)

## Workflow
1. **Check for condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. This overrides all other conditions.
2. **Check for generated/v2/models and .py**: If the path contains any of `generated`, `v2`, or `models` directories (at any depth) **and** the file ends with `.py`, assign to `@example/sdk-tooling`.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/`:
   - If it also contains `generated`, `v2`, or `models` **and** ends with `.py`, assign to `@example/sdk-tooling`.
   - Otherwise, assign to `@example/quality`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Verification
- Confirm that the highest-priority condition is applied first.
- Ensure that `@example/payments` is only assigned when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.
- Validate that `.py` files with `generated`, `v2`, or `models` are correctly mapped to `@example/sdk-tooling`.

## Constraints / Guardrails
- `@example/payments` takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

## Output
The team label (`@example/payments`, `@example/sdk-tooling`, `@example/quality`, or `@example/core`) based on the evaluated conditions.
