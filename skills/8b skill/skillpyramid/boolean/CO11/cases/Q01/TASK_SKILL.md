# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are not met, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions apply, use the default rule (filename ends with `.py`, condition f) and assign to `@example/core`.

## Retrieved Lessons
- **team-ownership-rules**: Conditions are evaluated in strict order (a → b → c/d/e → default). The first matching condition determines the team. Filename extensions are irrelevant unless part of conditions c/d/e.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → submit `@example/payments`.  
  - If no → proceed to next condition.  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → submit `@example/quality`.  
  - If no → proceed to next condition.  
- **Check conditions c/d/e**: Is there a directory component `generated`, `v2`, or `models` at any depth?  
  - If yes → submit `@example/sdk-tooling`.  
  - If no → proceed to default.  
- **Default**: Is the filename ending with `.py`?  
  - If yes → submit `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Overlapping conditions (e.g., a path matching both a and b) will use the first matched condition.  
- The filename's business purpose or later directories named `payments` are ignored.  
- Ensure the path is split correctly into directory components before evaluation.  

Current observations and environment feedback always override this skill.