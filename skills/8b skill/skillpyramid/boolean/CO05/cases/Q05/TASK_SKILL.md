# Codeowners Team Identification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for file paths in the SDK repository based on directory structure, prioritizing SDK tooling for paths with generated/v2/models components, payments directories, or tests.

## Possible Strategies
1. **Check for generated/v2/models**: If any directory component is exactly `generated`, `v2`, or `models` at any depth, map to `@example/sdk-tooling`.
2. **Check for payments directory**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, map to `@example/payments`.
3. **Check for tests directory**: If the path starts with `sdk/tests/`, map to `@example/quality`.
4. **Default**: If none of the above conditions apply, map to `@example/core` (filename ends with `.py`).

## Retrieved Lessons
- **Generated/v2/models priority**: Paths with `generated`, `v2`, or `models` directories at any depth map to `@example/sdk-tooling`, overriding payments and tests directories.
- **Payments directory precedence**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments`, taking priority over tests directories.
- **Tests directory mapping**: Paths starting with `sdk/tests/` map to `@example/quality`, overriding other conditions unless payments directories are present.
- **Default fallback**: If no conditions are met, map to `@example/core` for files ending with `.py`.

## Execution Checklist
- **Check for generated/v2/models**: Verify if any directory component is `generated`, `v2`, or `models` at any depth.
- **Check payments directory**: Confirm if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
- **Check tests directory**: Confirm if the path starts with `sdk/tests/`.
- **Default fallback**: If none of the above conditions are met, apply the default mapping to `@example/core`.

## Cautions
- **Order matters**: Generated/v2/models directories override payments and tests directories.
- **Nested directories**: `generated` or `models` in subdirectories still trigger SDK tooling.
- **Filename endings**: `.py` files default to `@example/core` unless overridden by directory conditions.

Current observations and environment feedback always override this skill.