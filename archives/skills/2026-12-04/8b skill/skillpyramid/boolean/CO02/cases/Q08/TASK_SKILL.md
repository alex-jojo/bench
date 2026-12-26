# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if path contains `generated`, `v2`, or `models` directories (conditions c/d/e) - assign to `@example/sdk-tooling`
3. If not, check if path is in a `payments` directory (condition a) - assign to `@example/payments`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories (`sdk/src/payments/`)
- Generated/v2/models directories are secondary to test/payments directories
- Filename extensions (`.py`, `.ts`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

## Execution Checklist
- Check if path starts with `sdk/tests/` - if yes, select `@example/quality`
- If not, check for `generated`/`v2`/`models` directories at any depth - if found, select `@example/sdk-tooling`
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` - if found, select `@example/payments`
- If none match, select `@example/core` as default

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Assumes directory structure follows specified patterns; may need adjustment for unconventional layouts
- Filename extensions do not influence team assignment decisions

Current observations and environment feedback always override this skill.