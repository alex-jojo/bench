# Team Ownership Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`.
2. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/core`.
3. Check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`.
4. Default to `@example/core` if none of the above conditions are met.

## Retrieved Lessons
- Prioritize condition a (payments directory) over other conditions.
- Conditions c/d/e (generated/v2/models) take precedence over condition b (tests directory).
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition.

## Execution Checklist
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes: Label as `@example/payments`.
- **Check condition c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
  - If yes: Label as `@example/core`.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes: Label as `@example/quality`.
- **Default**: If none of the above, label as `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a → c/d/e → b → default.
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition.
- `@example/payments` takes precedence over all other conditions when applicable.

Current observations and environment feedback always override this skill.