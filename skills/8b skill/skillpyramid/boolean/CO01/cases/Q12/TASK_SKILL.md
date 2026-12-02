# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on prioritized conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to `@example/payments`.
2. If no match for condition a, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/core`.
3. If no match for previous conditions, check if the path starts with `sdk/tests/` (condition b) → assign to `@example/quality`.
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- Prioritize condition a (payments directory) over other conditions.
- Use strict order: a → c/d/e → b → default.
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → select `@example/payments`.
- **Check condition c/d/e**: Is there a directory component `generated`, `v2`, or `models` at any depth?  
  - If yes → select `@example/core`.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → select `@example/quality`.
- **Default**: If none of the above → select `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a → c/d/e → b → default.
- Ensure path parsing accuracy, especially for nested directories.
- The filename's extension (e.g., `.ts`, `.py`) is irrelevant for team assignment.

Current observations and environment feedback always override this skill.