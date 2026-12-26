# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams based on directory patterns and file extensions.

## Possible Strategies
Evaluate path components against three ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check if any directory component is `generated`, `v2`, or `models` at any depth (conditions c, d, e).

If none of these apply, default to `@example/core`.

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Assign paths with `generated`, `v2`, or `models` to `@example/core` unless overridden by higher-priority conditions.
- **CO-co12-h12**: Paths starting with `sdk/tests/` should be assigned to `@example/quality`, even if they contain `models` or `v2`.
- **CO-co12-h17**: Paths starting with `sdk/tests/` and containing `models` are assigned to `@example/quality`, not `@example/payments`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes, assign to `@example/payments`.
   - If no, proceed.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign to `@example/quality` (overrides other conditions).
   - If no, proceed.
3. **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign to `@example/core`.
   - If no, default to `@example/core`.

## Cautions
- Directory pattern matching must account for any depth.
- The `payments` directory check must be immediately after `sdk/src/` or `sdk/tests/`.
- The presence of `generated`, `v2`, or `models` does not override `sdk/tests/` paths, which are assigned to `@example/quality` by rule.

Current observations and environment feedback always override this skill.