---
name: path-to-team-mapping-rules
description: |
  Determine the team owning a file path based on hierarchical conditions and default fallback.
---

# Path-to-Team-Mapping-Rules

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## When to Use
Use this rule when determining which team owns a file path in the `sdk/` directory structure.

## Inputs / Expected Context
- File path (e.g., `sdk/src/payments/v1/models/refund.py`)
- Directory structure with potential `generated`, `v2`, or `models` components

## Workflow
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e**: If the path contains `generated`, `v2`, or `models` at any depth, assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.

## Verification
- Confirm that `@example/payments` is applied to paths like `sdk/src/payments/...` or `sdk/tests/payments/...`.
- Ensure `@example/quality` is used for `sdk/tests/...` paths not matching `payments`.
- Validate `@example/core` for paths with `generated`, `v2`, or `models` directories.
- Verify `@example/sdk-tooling` is the fallback for unclassified paths.

## Constraints / Guardrails
- Condition a takes precedence over condition b.
- Presence of `generated`, `v2`, or `models` overrides condition b.
- File extensions (e.g., `.py`) do not affect team assignment unless explicitly stated in conditions.
- Avoid assuming `@example/core` applies to `sdk/tests/` paths unless `generated`, `v2`, or `models` are present.

## Output
Team label (`@example/payments`, `@example/quality`, `@example/core`, or `@example/sdk-tooling`) based on the evaluated conditions.
