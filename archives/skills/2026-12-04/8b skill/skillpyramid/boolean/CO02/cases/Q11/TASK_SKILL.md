# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a) - assign to `@example/payments`
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories
- Payments directories override generated/v2/models directories
- Filename extensions (e.g., `.ts`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

## Execution Checklist
- Check if path starts with `sdk/tests/` - if yes, select `@example/quality`
- If not, check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` - if yes, select `@example/payments`
- If not, check for any directory component being `generated`, `v2`, or `models` - if found, select `@example/sdk-tooling`
- If none match, select default `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Assumes directory structure follows specified patterns; may need adjustment for non-standard repository layouts
- Filename extensions (e.g., `.ts`) are explicitly ignored for team assignment

Current observations and environment feedback always override this skill.