# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) → assign to `@example/quality`
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → assign to `@example/payments`
3. If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories (`sdk/src/payments/` or `sdk/tests/payments/`)
- Generated/v2/models directories apply to any depth in the path
- Filename extensions (e.g., `.ts`) are irrelevant to team assignment

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
- If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones
- Generated/v2/models directories can appear at any depth in the path
- Filename extensions (like `.ts`) only trigger condition f (py files) 

Current observations and environment feedback always override this skill.