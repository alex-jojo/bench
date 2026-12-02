# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Parse the file path into components
2. Check conditions in priority order (a > b > c):
   - **Condition a**: Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
   - **Condition b**: Check if path starts with `sdk/tests/` → assign to @example/quality
   - **Condition c**: Check if path contains `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
3. If none of the conditions apply, use the default @example/core

## Retrieved Lessons
- Apply priority conditions (a > b > c) and default mapping as defined in team-ownership-rules
- Conditions must be evaluated in strict priority order
- Filename extensions (e.g., .py) are not part of the conditions

## Execution Checklist
- Verify path starts with `sdk/tests/` (condition b) → assign @example/quality
- If condition b fails, check for `generated`, `v2`, or `models` at any depth (condition c) → assign @example/sdk-tooling
- If all conditions fail, use default @example/core

## Cautions
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false
- Ensure path parsing is accurate, especially for nested directories

Current observations and environment feedback always override this skill.