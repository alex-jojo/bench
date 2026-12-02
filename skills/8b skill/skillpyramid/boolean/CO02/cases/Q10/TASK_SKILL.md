# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if payments directory is immediately after `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (condition b) over payments directories (condition a)
- Payments directories (condition a) override generated/v2/models directories (conditions c/d/e)
- Filename extensions (e.g., `.py`, `.ts`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if payments directory is immediately after `sdk/src/` or `sdk/tests/` (condition a)
- If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- If none apply, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Assumes directory structure follows documented rules
- May fail if path contains conflicting directory patterns

Current observations and environment feedback always override this skill.