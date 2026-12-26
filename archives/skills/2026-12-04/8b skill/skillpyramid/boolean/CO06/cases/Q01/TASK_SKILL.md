# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
2. If not, check if the path starts with `sdk/tests/` → assign to @example/quality
3. If not, check if any directory component matches `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
4. If none of the above, default to @example/core

## Retrieved Lessons
- **team-ownership-rules**: Applies conditions in order of priority (a > b > c) with a default fallback. Conditions are evaluated strictly in sequence, and the first true condition determines the team.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → select @example/payments
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → select @example/quality
- **Check condition c**: Does any directory component match `generated`, `v2`, or `models`?  
  - If yes → select @example/sdk-tooling
- **Default**: If all conditions fail → select @example/core

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c).  
- The default applies only if all conditions are false.  
- Filename extensions (e.g., `.py`) are not considered in conditions.  
- The presence of `generated`, `v2`, or `models` in any directory component (not just immediate parent) triggers @example/sdk-tooling.  

Current observations and environment feedback always override this skill.