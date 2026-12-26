# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path conditions in sequence and applying the first matching team ownership rule.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b)
2. Check for payments directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
3. Check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- Prioritize payments directory checks (condition a) over other conditions
- Test paths starting with `sdk/tests/` but not matching payments pattern go to `@example/quality`
- Paths containing `v2` directory component map to `@example/sdk-tooling`
- Always verify test paths don't match payments pattern

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
  - If yes, check if it matches payments pattern (condition a)
    - If yes, return `@example/payments`
    - If no, return `@example/quality`
- If condition a not met, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
  - If any found, return corresponding team
- If none of the above, default to `@example/core`

## Cautions
- Default to `@example/core` if no conditions match
- Prioritize payments directory checks over other conditions
- Verify test paths don't match payments pattern
- Don't consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

Current observations and environment feedback always override this skill.