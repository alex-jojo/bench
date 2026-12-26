# determine-file-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team ownership for a file path using the repository's CODEOWNERS policy by analyzing the path's directory structure and starting prefixes.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
3. Check for other directory components like `generated` (c), `v2` (d), or `models` (e) at any depth.
4. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co12-h20**: Delegates team determination to a shared logic skill for paths in `sdk/tests/`.
- **CO-co12-h07**: Uses shared logic to determine team ownership for paths in `sdk/tests/payments/`.
- **CO-co12-h17**: Applies path analysis to test files using shared logic.

## Execution Checklist
- **Check path prefix**: Does the path start with `sdk/tests/`? If yes, condition b is true.
- **Check directory after `sdk/tests/`**: Is the next directory `payments`? If yes, condition a is true.
- **Check for other components**: Look for `generated`, `v2`, or `models` in any directory component.
- **Apply conditions in order**: Use the first true condition (a, b, c, d, e). If none apply, default to `@example/core`.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e).
- Prioritize condition a over condition b if both are true.
- Verify directory components at all depths, not just immediate parents.
- The default team (`@example/core`) is used only when none of the conditions are met.

Current observations and environment feedback always override this skill.