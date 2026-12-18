# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in the SDK repository by evaluating directory structure and filename patterns against prioritized conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b) → assign to `@example/quality`
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) → assign to `@example/sdk-tooling`
4. If all else fails, check if the filename ends with `.py` (condition f) → assign to `@example/core`

## Retrieved Lessons
- **sdk-team-ownership-rules**: Prioritize conditions in strict order (a > b > c/d/e > f). Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories. `.py` files default to `@example/core` only if no other conditions apply.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/tests/payments/`?  
  - If yes → select `@example/payments`  
  - If no → proceed to condition b  
- **Check condition b**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?  
  - If yes → select `@example/quality`  
  - If no → proceed to conditions c/d/e  
- **Check conditions c/d/e**: Is any directory component `generated`, `v2`, or `models`?  
  - If yes → select `@example/sdk-tooling`  
  - If no → proceed to condition f  
- **Check condition f**: Does the filename end with `.py`?  
  - If yes → select `@example/core`  

## Cautions
- Conditions are evaluated in strict order: a > b > c/d/e > f. Higher-priority conditions override lower ones.  
- Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories.  
- `.py` files default to `@example/core` only if no other conditions apply.  
- This skill assumes standard repository layout; non-standard paths may require manual review.  

Current observations and environment feedback always override this skill.