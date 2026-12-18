# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) → @example/sdk-tooling
4. If not, default to @example/core

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to @example/payments (condition a)
- The presence of `v2` directories does not override condition a when it is satisfied
- Generated/models/v2 directories typically map to @example/sdk-tooling unless condition a is met
- Test files (starting with `sdk/tests/`) map to @example/quality unless overridden by other conditions

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
  - If yes → select @example/payments
- If not, check if path starts with `sdk/tests/` (condition b)
  - If yes → select @example/quality
- If not, check for any directory named `generated`, `v2`, or `models` (conditions c/d/e)
  - If found → select @example/sdk-tooling
- If none of the above, select @example/core

## Cautions
- Condition a takes precedence over all other conditions
- Avoid assuming test files (condition b) for `src` directories
- The presence of `v2` directories does not override condition a when satisfied
- Verify all conditions in order before using the default

Current observations and environment feedback always override this skill.