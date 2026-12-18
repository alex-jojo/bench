# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map a file path to the correct team ownership label using prioritized directory and filename conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b) → assign to `@example/quality`
3. If neither a nor b apply, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) → assign to `@example/sdk-tooling`
4. If all else fails, check if the filename ends with `.py` (condition f) → assign to `@example/core`

## Retrieved Lessons
- **sdk-team-ownership-rules**: Prioritize conditions in order (a → b → c/d/e → f). Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories. `.py` files default to `@example/core` only if no other conditions apply.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → select `@example/payments`  
  - If no → proceed to condition b  
- **Check condition b**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?  
  - If yes → select `@example/quality`  
  - If no → proceed to conditions c/d/e  
- **Check conditions c/d/e**: Is any directory component `generated`, `v2`, or `models` at any depth?  
  - If yes → select `@example/sdk-tooling`  
  - If no → proceed to condition f  
- **Check condition f**: Does the filename end with `.py`?  
  - If yes → select `@example/core`  

## Cautions
- Conditions must be evaluated in strict order: a > b > (c/d/e) > f.  
- Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories.  
- `.py` files default to `@example/core` only if no other conditions apply.  
- Avoid assuming filename suffixes (like `.py`) override directory-based conditions unless explicitly stated.  

Current observations and environment feedback always override this skill.