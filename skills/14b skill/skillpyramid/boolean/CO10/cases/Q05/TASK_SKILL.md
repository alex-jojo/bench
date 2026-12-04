# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk` directory based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e+f) to determine team ownership:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories (at any depth) combined with a `.py` file (conditions c/d/e+f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **path-to-team-assignment-rules**: Provides a framework for evaluating file paths against CODEOWNERS conditions, emphasizing that `@example/payments` takes precedence when the immediate subdirectory under `sdk/src/` or `sdk/tests/` is `payments`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? 
   - If yes, assign to `@example/payments` and stop further checks.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, proceed to check for `generated`, `v2`, or `models` directories (at any depth) and a `.py` file.
     - If all are present, assign to `@example/sdk-tooling`.
     - If not, assign to `@example/quality`.
3. **Check conditions c/d/e+f**: Does the path contain any of `generated`, `v2`, or `models` directories (at any depth) and end with `.py`?
   - If yes, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- `@example/payments` takes precedence over all other conditions. Ensure it is checked first.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

Current observations and environment feedback always override this skill.