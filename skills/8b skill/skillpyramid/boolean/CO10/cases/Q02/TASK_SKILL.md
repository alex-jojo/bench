# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to files based on their path structure using prioritized condition evaluation. Maps paths to teams using the CODEOWNERS policy rules.

## Possible Strategies
1. Check if path matches condition a (payments directory in sdk/src or sdk/tests)
2. If not, check if path starts with sdk/tests/ (condition b)
3. If not, check for generated/v2/models directories (conditions c/d/e)
4. Default to core team if no conditions match

## Retrieved Lessons
- Condition a (payments directory) takes priority over other conditions
- sdk/tests/ paths default to quality team unless payments directory is present
- generated/v2/models directories map to sdk-tooling team when no higher-priority conditions apply
- .py files are only relevant for fallback when no other conditions match

## Execution Checklist
1. **Check condition a**: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → Team: @example/payments  
   - If no → Proceed to next condition

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → Team: @example/quality  
   - If no → Proceed to next condition

3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` directories (at any depth)?  
   - If yes → Team: @example/sdk-tooling  
   - If no → Proceed to default

4. **Default**: If no conditions match → Team: @example/core

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c/d/e > default)
- Filename extensions (condition f) are only considered when no other conditions apply
- Nested `payments` directories do not override the initial payments directory check
- Always verify the path structure matches the exact conditions before assigning ownership

Current observations and environment feedback always override this skill.