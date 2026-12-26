# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories (`sdk/src/payments/`)
- Generated/v2/models directories are secondary to test/payments directories
- Filename extensions (e.g., `.py`) are irrelevant to team assignment

## Execution Checklist
- Check if path starts with `sdk/tests/` - if yes, select `@example/quality`
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` - if yes, select `@example/payments`
- If not, check for any directory component being `generated`, `v2`, or `models` - if found, select `@example/sdk-tooling`
- If none of the above, select `@example/core` as default

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Nested directories are evaluated for conditions at any depth
- Assumes directory structure follows specified rules; may fail if path contains unexpected directory patterns

Current observations and environment feedback always override this skill.