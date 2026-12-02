# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership labels based on prioritized directory structure rules.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if payments directory follows `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (condition b) over payments directories (condition a)
- Payments directories (condition a) override generated/v2/models directories (conditions c/d/e)
- Filename extensions (e.g., `.ts`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

## Execution Checklist
- Split the path into components
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if payments directory follows `sdk/src/` or `sdk/tests/` (condition a)
- If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Test directories (condition b) take precedence over payments directories (condition a) even if both are present
- Ensure path components are split correctly and conditions are evaluated in order

Current observations and environment feedback always override this skill.