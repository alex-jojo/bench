# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories
- Generated/v2/models directories are secondary to test/payments directories
- Filename extensions (e.g., `.py`) are irrelevant to team assignment

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a)
- If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order
- Nested directories are evaluated for conditions at any depth
- Filename extensions only apply if no directory conditions match

Current observations and environment feedback always override this skill.