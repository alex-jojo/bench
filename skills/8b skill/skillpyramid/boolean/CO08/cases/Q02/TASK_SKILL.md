# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. Split the file path into directory components and identify the filename
2. Check if the path starts with `sdk/tests/payments/` (condition a) - this takes priority over other conditions
3. If condition a is satisfied, assign to @example/payments regardless of other directory components
4. If condition a is not satisfied, check for directory components in this order: 
   - v2 (condition d) → @example/payments
   - models (condition e) → @example/quality
   - generated (condition c) → @example/sdk-tooling
5. If none of the above, check if path starts with `sdk/tests/` (condition b) → @example/quality
6. Default to @example/core if no conditions match

## Retrieved Lessons
- The team-ownership skill demonstrates that condition a (payments directory immediately after sdk/src or sdk/tests) takes priority over all other conditions
- The presence of `v2` directories (condition d) can override default behavior but only if condition a is not met
- The `models` directory (condition e) maps to @example/quality but only when higher priority conditions are not satisfied
- The `generated` directory (condition c) maps to @example/sdk-tooling but only when higher priority conditions are not satisfied

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if the path starts with `sdk/tests/payments/` (condition a)
- If condition a is true, select @example/payments
- If condition a is false, check for directory component `v2` (condition d)
- If condition d is true, select @example/payments
- If condition d is false, check for directory component `models` (condition e)
- If condition e is true, select @example/quality
- If condition e is false, check for directory component `generated` (condition c)
- If condition c is true, select @example/sdk-tooling
- If condition c is false, check if path starts with `sdk/tests/` (condition b)
- If condition b is true, select @example/quality
- If none of the above, select @example/core

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- The presence of `v2` directories (condition d) only matters when condition a is not satisfied
- The `models` directory (condition e) only maps to @example/quality when higher priority conditions are not satisfied
- The `generated` directory (condition c) only maps to @example/sdk-tooling when higher priority conditions are not satisfied
- Filename patterns (like .py) are only used as a default when no directory conditions match

Current observations and environment feedback always override this skill.