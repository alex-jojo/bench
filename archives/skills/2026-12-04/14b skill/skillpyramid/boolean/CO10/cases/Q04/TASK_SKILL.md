# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. If not, check for presence of `generated`, `v2`, or `models` directories at any depth combined with `.py` files.
3. If the path starts with `sdk/tests/` and does not meet condition a, default to `@example/quality` unless overridden by generated/models and `.py`.

## Retrieved Lessons
- "path-to-team-assignment-rules" provides a structured approach to evaluating directory structures and conditions for team assignment.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign to `@example/payments`.
2. **Check for generated/models/v2 and .py**: Does the path contain any of `generated`, `v2`, or `models` (at any depth) **and** does the file end with `.py`?
   - If yes, assign to `@example/sdk-tooling`.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/` and none of the above conditions apply, assign to `@example/quality`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Always prioritize condition a (payments directory) over other conditions.
- Ensure that `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `@example/payments` is only assigned when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.

Current observations and environment feedback always override this skill.