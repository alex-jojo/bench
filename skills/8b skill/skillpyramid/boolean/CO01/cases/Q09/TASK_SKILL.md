# File Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/core`.
3. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **co-team-assignment**: Prioritizes conditions a, then c/d/e, then b, with explicit path pattern matching. The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition. `@example/payments` takes precedence over all other conditions when applicable.

## Execution Checklist
- **Check if path matches condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes: Assign to `@example/payments`.  
  - If no: Proceed to next condition.  
- **Check if any directory component matches c/d/e**: Is `generated`, `v2`, or `models` present in any directory level?  
  - If yes: Assign to `@example/core`.  
  - If no: Proceed to next condition.  
- **Check if path matches condition b**: Does the path start with `sdk/tests/`?  
  - If yes: Assign to `@example/quality`.  
  - If no: Use default.  
- **Default**: Assign to `@example/core`.

## Cautions
- Conditions are evaluated in strict order: a → c/d/e → b → default.  
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition.  
- `@example/payments` takes precedence over all other conditions when applicable.  
- Current observations and environment feedback always override this skill.