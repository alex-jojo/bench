# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating directory structure and filename rules, prioritizing conditions as defined in the CODEOWNERS policy.

## Possible Strategies
1. **Check for `sdk/tests/` prefix (condition b)**: If true, map to `@example/quality`.
2. **Check for `payments` directory (condition a)**: If true, map to `@example/payments`.
3. **Check for `v2` directory (condition d)**: If true, map to `@example/quality`.
4. **Check for `generated` directory (condition c)**: If true, default to `@example/core`.
5. **Check for `models` directory (condition e)**: If true, default to `@example/core`.
6. **Default**: If none of the above, map to `@example/core`.

## Retrieved Lessons
- **Condition a (payments directory)**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` (CO-co07-h15). However, deeper directory structures may override this (CO-co07-h04).
- **Condition b (sdk/tests/)**: Paths starting with `sdk/tests/` map to `@example/quality` (CO-co07-h02), but this may be overridden by nested `payments` directories (CO-co07-h03).
- **Condition d (v2)**: `v2` directories map to `@example/quality` (CO-co07-h07), but this may conflict with other conditions.
- **Condition c (generated)**: `generated` directories do not consistently map to `@example/sdk-tooling` (CO-co07-h18).
- **Default**: Use `@example/core` if no conditions match (CO-co07-h18).

## Execution Checklist
1. **Check if path starts with `sdk/tests/`**:
   - If true, label as `@example/quality` and stop.
2. **Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`**:
   - If true, label as `@example/payments` and stop.
3. **Check if any directory component is `v2`**:
   - If true, label as `@example/quality` and stop.
4. **Check if any directory component is `generated`**:
   - If true, label as `@example/core` and stop.
5. **Check if any directory component is `models`**:
   - If true, label as `@example/core` and stop.
6. **Default**:
   - Label as `@example/core`.

## Cautions
- **Condition a overrides condition b**: Even if a path starts with `sdk/tests/`, a nested `payments` directory may override to `@example/payments`.
- **Condition d conflicts with condition a**: `v2` directories may map to `@example/quality`, but this could conflict with `payments` directories.
- **Generated directories are ambiguous**: `generated` directories may not consistently map to `@example/sdk-tooling` and should default to `@example/core` unless evidence suggests otherwise.
- **Default behavior**: Only use `@example/core` when no other conditions apply.

Current observations and environment feedback always override this skill.