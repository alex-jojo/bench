---
name: sdk-tooling-payments
description: |
  Determines team ownership for paths involving payments directories or generated/v2/models components, prioritizing SDK tooling for overlapping conditions.
---

# SDK Tooling Payments Team Mapping

## Purpose
Identify the correct team for file paths based on directory structure, prioritizing SDK tooling for paths with generated/v2/models components, payments directories, or tests.

## When to Use
When evaluating file paths in the SDK repository to determine team ownership, particularly for paths with nested directories or special components.

## Inputs / Expected Context
- File path to analyze
- Repository structure with `sdk/src/`, `sdk/tests/`, and nested directories

## Workflow
1. **Check for generated/v2/models**: If any directory component is exactly `generated`, `v2`, or `models` at any depth, map to `@example/sdk-tooling`.
2. **Check for payments directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, map to `@example/payments`.
3. **Check for tests directory**: If the path starts with `sdk/tests/`, map to `@example/quality`.
4. **Default**: If none of the above conditions apply, map to `@example/core` (filename ends with `.py`).

## Verification
- Confirm presence of `generated`, `v2`, or `models` directories at any depth for `@example/sdk-tooling`.
- Validate that `sdk/src/payments/` or `sdk/tests/payments/` routes to `@example/payments`.
- Ensure `sdk/tests/` paths are assigned to `@example/quality`.

## Constraints / Guardrails
- **Order matters**: `generated/v2/models` directories override `payments` and `tests` directories.
- **Nested directories**: `generated` or `models` in subdirectories still trigger SDK tooling.
- **Filename endings**: `.py` files default to `@example/core` unless overridden by directory conditions.

## Output
- Team ownership label: `@example/sdk-tooling`, `@example/payments`, `@example/quality`, or `@example/core`.
