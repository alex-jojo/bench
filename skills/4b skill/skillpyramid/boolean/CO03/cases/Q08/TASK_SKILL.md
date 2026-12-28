# Determine Team from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Analyze the file path components against the prioritized conditions (a, b, c) in order.
2. Check if the path starts with `sdk/tests/payments/` (condition a).
3. If not, check if the path starts with `sdk/tests/` (condition b).
4. If not, check for the presence of `generated`, `v2`, or `models` directories (condition c).
5. If none of the conditions are met, use the default team.

## Retrieved Lessons
- **CO-co03-h13**: Assigns test files in `sdk/tests/payments/...` to `@example/payments` team.
- **co-co03-h05**: Delegates team assignment for files in `sdk/tests/...` with `models` directories to `payments-module-logic`.
- **co-co03-h19-revised**: Assigns team based on `generated` directory, with reuse of `payments-module-logic` for overlapping paths.

## Execution Checklist
- Check if the path starts with `sdk/tests/payments/`:
  - If yes, assign team `@example/payments`.
- Else, check if the path starts with `sdk/tests/`:
  - If yes, assign team `@example/sdk-tooling`.
- Else, check for the presence of `generated`, `v2`, or `models` directories:
  - If any are present, assign team `@example/core` or `@example/sdk-tooling` based on priority.
- If none of the conditions are met, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order: a > b > c.
- `generated`, `v2`, and `models` directories are only considered if they do not override condition a.
- Ensure the path is analyzed correctly for directory components at any depth.
- The default team (`@example/core`) is used only when all conditions fail.

Current observations and environment feedback always override this skill.