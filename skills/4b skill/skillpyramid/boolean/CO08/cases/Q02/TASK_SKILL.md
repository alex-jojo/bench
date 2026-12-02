# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path by evaluating directory and filename conditions in order.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. Check if the directory immediately after `sdk/tests/` is `payments` (condition a).
3. Check for `generated`, `v2`, or `models` directories (conditions c, d, e).
4. Check if the filename ends with `.py` (condition f).
5. Use the default team `@example/core` if none of the conditions are met.

## Retrieved Lessons
- **Condition a** (directory after `sdk/tests/` is `payments`) takes precedence over condition b.
- **Condition b** (path starts with `sdk/tests/`) is evaluated first but is overridden if condition a is true.
- **Condition e** (directory component is `models`) can override condition a in specific cases, as seen in CO-co08-h06.

## Execution Checklist
- **Check condition a**: The directory immediately after `sdk/tests/` is `payments`. This path satisfies condition a.
- **Check condition b**: The path starts with `sdk/tests/`, but condition a is already true, so it is not used.
- **Check conditions c, d, e**: The path contains `generated` and `models` directories, but condition a is prioritized.
- **Check condition f**: The filename ends with `.py`, but this does not override condition a.
- **Default**: If none of the conditions are met, use `@example/core`.

## Cautions
- Ensure conditions are evaluated in order: a → b → c → d → e → f.
- Verify that directory components are checked at any depth.
- The presence of `generated` or `models` directories does not override condition a unless explicitly stated.
- Always prioritize the first true condition in the ordered evaluation.