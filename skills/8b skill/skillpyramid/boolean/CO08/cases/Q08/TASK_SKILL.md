# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If yes, assign to @example/payments
2. If not, check for directory component `v2` (condition d)
   - If found, assign to @example/payments
3. If not, check for directory component `models` (condition e)
   - If found, assign to @example/quality
4. If not, check for directory component `generated` (condition c)
   - If found, assign to @example/sdk-tooling
5. If not, check if the path starts with `sdk/tests/` (condition b)
   - If yes, assign to @example/quality
6. Default to @example/core if none of the above conditions match

## Retrieved Lessons
- Condition a takes precedence over other conditions
- The presence of `v2` directories overrides default behavior
- `models` directories map to @example/quality
- `generated` directories map to @example/sdk-tooling
- `sdk/tests/` paths map to @example/quality

## Execution Checklist
- Split the path into directory components
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
  - If true, select @example/payments
- If condition a is false, check for directory component `v2` (condition d)
  - If true, select @example/payments
- If conditions a and d are false, check for directory component `models` (condition e)
  - If true, select @example/quality
- If conditions a, d, and e are false, check for directory component `generated` (condition c)
  - If true, select @example/sdk-tooling
- If conditions a, d, e, and c are false, check if the path starts with `sdk/tests/` (condition b)
  - If true, select @example/quality
- If all conditions are false, select @example/core

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions must be checked for .py specifically
- Generated directories may appear at any depth but do not override earlier conditions
- The presence of `v2` directories overrides default behavior

Current observations and environment feedback always override this skill.