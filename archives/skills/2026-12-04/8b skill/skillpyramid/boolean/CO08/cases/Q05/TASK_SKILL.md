# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership according to repository CODEOWNERS policy by analyzing path structure.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check for `sdk/tests/` prefix (condition b)
3. If not, look for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- payments-directory-check: Prioritize checking for 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/' as the primary ownership indicator

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If true, select `@example/payments`
- If false, check if path starts with `sdk/tests/` (condition b)
- If true, select `@example/quality`
- If false, check for any `generated`, `v2`, or `models` directories (conditions c/d/e)
- If any of these directories exist, select `@example/sdk-tooling`
- If none of the conditions match, select `@example/core`

## Cautions
- Assumes consistent path structure as described in the task rules
- Does not account for potential future changes to directory naming conventions
- Conditions are evaluated in order, with condition a taking priority over others

Current observations and environment feedback always override this skill.