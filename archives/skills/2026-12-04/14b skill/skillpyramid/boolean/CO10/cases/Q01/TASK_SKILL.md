# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories using hierarchical conditions involving directory structure and file type.

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (highest priority).
2. If not, check for presence of `generated`, `v2`, or `models` directories combined with `.py` files.
3. For `sdk/tests/` paths, apply secondary checks for generated/v2/models and `.py` files.
4. Default to `@example/core` if no conditions match.

## Retrieved Lessons
[path-to-team-assignment-rules] contributes logic for evaluating path components against ownership rules, emphasizing:
- `@example/payments` takes precedence over all other conditions when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign to `@example/payments`.
2. **Check for generated/v2/models and .py**: If the path contains any of `generated`, `v2`, or `models` (at any depth) **and** ends with `.py`, assign to `@example/sdk-tooling`.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/` and does not meet the above conditions, assign to `@example/quality`.
4. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Always evaluate conditions in the specified order; later conditions may override earlier ones if not properly sequenced.
- `@example/payments` takes precedence over all other conditions.
- `.py` files with `generated`, `v2`, or `models` directories override `@example/quality` and other lower-priority rules.
- Avoid assuming file extensions or directory structures not explicitly stated in the current observation.

Current observations and environment feedback always override this skill.