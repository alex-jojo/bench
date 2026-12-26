# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on repository-specific CODEOWNERS rules, evaluating path components against predefined conditions.

## Possible Strategies
1. Check if the path contains a directory component exactly `generated`, `v2`, or `models` (conditions c, d, e). 
2. If none of the above, check if the path starts with `sdk/tests/` (condition b).
3. If none of the above, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co03-h19**: The presence of `generated`, `v2`, or `models` in any directory component overrides earlier conditions.
- **CO-co03-h03**: Paths starting with `sdk/tests/` map to `@example/quality`.
- **CO-co03-h13**: Paths with `sdk/tests/payments/` as the immediate parent directory map to `@example/payments`.

## Execution Checklist
- Check if the path contains `generated`, `v2`, or `models` in any directory component. If yes, assign `@example/sdk-tooling`.
- If not, check if the path starts with `sdk/tests/`. If yes, assign `@example/quality`.
- If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`. If yes, assign `@example/payments`.
- If none of the above, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in the order: c (generated/v2/models) → b (sdk/tests) → a (payments).
- Verify that `generated`, `v2`, and `models` are directory components, not filenames.
- The default team (`@example/core`) is used only when no conditions are met.