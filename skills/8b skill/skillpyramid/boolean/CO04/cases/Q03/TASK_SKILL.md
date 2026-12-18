# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a changed file based on its path, using a prioritized evaluation of directory structure and filename patterns.

## Possible Strategies
1. **Check for payments directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for generated/v2/models directories**: If any of these directories exist at any depth, assign to `@example/core`.
3. **Check for sdk/tests prefix**: If the path starts with `sdk/tests/` but no higher-priority conditions are met, assign to `@example/sdk-tooling`.
4. **Default to quality**: If no conditions match, assign to `@example/quality` (filename ends with `.py`).

## Retrieved Lessons
- **CO-co04-h19**: Paths starting with `sdk/tests/` map to `@example/sdk-tooling` unless overridden by `generated`, `v2`, or `models` directories.
- **CO-co04-h08**: Paths meeting condition `b` (sdk/tests/) may map to `@example/quality` if not overridden, but this remains untested.
- **CO-co04-h13**: Paths with `sdk/tests/payments/` (condition `a`) map to `@example/payments`, overriding other conditions.
- **CO-co04-h15**: Condition `a` (payments directory) takes precedence over `b` (sdk/tests/ prefix).
- **CO-co04-h06**: Paths starting with `sdk/tests/` map to `@example/sdk-tooling` by default.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
  - If yes → `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/`?
  - If yes → `@example/sdk-tooling`
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
  - If yes → `@example/core`
- **Default**: If no conditions match and the filename ends with `.py` → `@example/quality`

## Cautions
- **Condition order is critical**: Payments directories (`a`) > `generated/v2/models` (`c/d/e`) > `sdk/tests/` (`b`).
- **Default fallback**: Only applies if no conditions match and the filename ends with `.py`.
- **Conflicting conditions**: If a path satisfies both `a` and `b`, `a` takes precedence due to evaluation order.

Current observations and environment feedback always override this skill.