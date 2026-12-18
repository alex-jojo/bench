# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label to a file path based on prioritized directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b) → assign to `@example/quality`
3. If neither a nor b apply, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/sdk-tooling`
4. If none of the above conditions apply, use the default label `@example/core`

## Retrieved Lessons
- The team ownership logic prioritizes conditions in strict order: a > b > c/d/e.
- File extensions (e.g., `.py`) are not considered in this logic.
- Nested directories must be evaluated for all conditions.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?  
  - If yes → `@example/quality`
- **Check conditions c/d/e**: Is any directory component `generated`, `v2`, or `models`?  
  - If yes → `@example/sdk-tooling`
- **Default**: If none of the above apply → `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order. 
- The default label should only be used when none of the conditions apply. 
- Path components must be analyzed at all depths for conditions c/d/e. 

Current observations and environment feedback always override this skill.