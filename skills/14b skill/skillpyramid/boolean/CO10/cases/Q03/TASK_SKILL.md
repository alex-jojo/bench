# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, and derived combinations) to determine the team, prioritizing the first matching rule:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If false, check if the path starts with `sdk/tests/` (condition b).
3. If false, check for presence of `generated`, `v2`, or `models` directories (at any depth) combined with a `.py` file extension.
4. Default to `@example/core` if no conditions match.

## Retrieved Lessons
[path-to-team-assignment-rules] provides structural logic for mapping paths to teams, emphasizing:
- `@example/payments` takes precedence when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

## Execution Checklist
1. **Check condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If yes, assign `@example/payments` (overrides all other conditions).
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, proceed to check for `generated`, `v2`, or `models` directories (at any depth) and `.py` extension:
     - If both present, assign `@example/sdk-tooling`.
     - If not, assign `@example/quality`.
3. **Check conditions c/d/e**: Are any directories (at any depth) `generated`, `v2`, or `models` AND does the file end with `.py`?
   - If yes, assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Ensure condition evaluation order is strictly followed (`@example/payments` takes precedence).
- Deeper directory structures (e.g., `v1/custom/codecs/`) do not override condition a if the immediate subdirectory is `payments`.
- `@example/sdk-tooling` is only assigned when `generated`, `v2`, or `models` directories (at any depth) are present **and** the file ends with `.py`.

Current observations and environment feedback always override this skill.