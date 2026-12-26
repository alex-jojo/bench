# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical directory conditions and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → team `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (but not `sdk/tests/payments/`) (condition b) → team `@example/quality`
3. If neither, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → team `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- **team-assignment-rule**: Uses strict priority order for path conditions. Conditions are evaluated sequentially, with filename extensions only considered if explicitly tied to a condition. Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by priority order.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
  - If yes → select `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?
  - If yes → select `@example/quality`
- **Check condition c/d/e**: Is any directory component `generated`, `v2`, or `models`?
  - If yes → select `@example/sdk-tooling`
- **Default**: If no conditions match → select `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order. For example, `sdk/tests/payments/` always overrides `sdk/tests/`.
- The presence of `models` in any directory level (e.g., `sdk/src/orders/models/`) triggers `@example/sdk-tooling`.
- Filename extensions (e.g., `.ts`, `.py`) are not considered unless explicitly tied to a condition.

Current observations and environment feedback always override this skill.