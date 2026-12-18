# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory and filename patterns against priority rules.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.
3. Else, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`.
4. Else, check if the filename ends with `.py` (condition **f**). If yes, assign to `@example/core`.
5. Else, use the default fallback to `@example/core`.

## Retrieved Lessons
- Prioritize payments directory, tests directory, generated/v2/models directories, and filename suffix in that order.
- Conditions are evaluated in the specified order with strict fallback logic.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes → `@example/payments`  
  - If no → proceed to next condition
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality`  
  - If no → proceed to next condition
- **Check condition c/d/e**: Is any directory component exactly `generated`, `v2`, or `models`?  
  - If yes → `@example/sdk-tooling`  
  - If no → proceed to next condition
- **Check condition f**: Does the filename end with `.py`?  
  - If yes → `@example/core`  
  - If no → use default fallback
- **Default fallback**: Assign to `@example/core` if all previous conditions fail

## Cautions
- Assumes directory structure follows standard patterns; may need adjustment for non-standard repositories
- The filename suffix `.py` only triggers the default if none of the previous conditions are met
- Conditions must be evaluated in strict priority order

Current observations and environment feedback always override this skill.