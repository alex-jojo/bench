# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure patterns and filename conventions against predefined team ownership rules.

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
- Use strict condition ordering: payments directory check (a) overrides all other conditions
- v2 directories override default behavior for payments team
- models directories map to quality team
- generated directories map to sdk-tooling team
- sdk/tests paths map to quality team
- .py filenames only affect default case

## Execution Checklist
- Verify path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- Check for `v2` directory at any depth → if found, select @example/payments
- Check for `models` directory at any depth → if found, select @example/quality
- Check for `generated` directory at any depth → if found, select @example/sdk-tooling
- Verify path starts with `sdk/tests/` → if yes, select @example/quality
- If none match, select @example/core

Current observations and environment feedback always override this skill.