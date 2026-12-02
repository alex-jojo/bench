# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if path matches payments directory (a)
2. Check if path starts with sdk/tests (b)
3. Check for generated/v2/models directories (c/d/e)
4. Use default if all conditions fail

## Retrieved Lessons
- Uses priority conditions and default mapping for file path analysis
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false
- Filename extensions (e.g., .py) are not part of the conditions

## Execution Checklist
Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments  
If not, check if path starts with `sdk/tests/` → if yes, select @example/quality  
If not, check if path contains `generated`, `v2`, or `models` at any depth → if yes, select @example/sdk-tooling  
If none of the above, select @example/core

## Cautions
- Assumes path components follow exact directory structures
- Conditions are evaluated in strict priority order
- Default applies only if all conditions are false
- Filename extensions are not considered in conditions

Current observations and environment feedback always override this skill.