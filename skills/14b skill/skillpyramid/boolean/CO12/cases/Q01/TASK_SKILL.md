# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file path based on predefined conditions and historical evidence.

## Possible Strategies
Evaluate the path against ordered conditions: 
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **generated-model-directory-core-assignment**: If `generated`, `v2`, or `models` directories are present at any depth, assign to `@example/core`, but only if condition a is not met.
- **CO-co12-h07**: Paths starting with `sdk/tests/payments/` (satisfying condition a) are assigned to `@example/payments`, even with nested `generated` or `v2` directories.
- **CO-co12-h16**: Condition a (immediate `payments` directory under `sdk/src` or `sdk/tests`) takes precedence over later components like `models` or `v1`.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign to `@example/payments`.
2. **Check Condition b**: If condition a is false, does the path start with `sdk/tests/`?
   - If yes, assign to `@example/quality`.
3. **Check Conditions c/d/e**: If conditions a and b are false, does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Condition a (immediate `payments` directory) takes precedence over all other conditions.
- Presence of `generated`, `v2`, or `models` only affects assignment if condition a is false.
- File extensions (e.g., `.ts`, `.py`) do not influence team assignment directly.
- Historical evidence confirms that `sdk/tests/payments/` paths map to `@example/payments` regardless of nested directories.

Current observations and environment feedback always override this skill.