# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure against ordered conditions mapping to team labels.

## Possible Strategies
1. Check if path matches payments directory (a)
2. Check if path starts with tests directory (b)
3. Check for presence of generated/v2/models directories (c/d/e)

## Retrieved Lessons
- Use directory structure to determine ownership as defined in the CODEOWNERS policy
- Conditions are evaluated in the order: a → b → (c/d/e)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If neither, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- Default to `@example/core` if no conditions are met

## Cautions
- Assumes directory structure follows specified patterns
- The filename ending with `.ts` does not affect team assignment
- Conditions must be evaluated in strict order

Current observations and environment feedback always override this skill.