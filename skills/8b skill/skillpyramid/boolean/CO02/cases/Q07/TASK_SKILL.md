# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership to one of four teams based on directory structure rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (highest priority)
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is exactly `payments`
3. If not, check for any directory component being `generated`, `v2`, or `models`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories
- Generated/v2/models directories are secondary to test/payments directories
- Filename extensions (like `.ts`) are irrelevant to team assignment

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` → if yes, select `@example/payments`
- If not, check for any directory component being `generated`, `v2`, or `models` → if found, select `@example/sdk-tooling`
- If none of the above, select `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order
- Ensure directory checks include nested directories at any depth
- Filename extensions should not influence team assignment decisions

Current observations and environment feedback always override this skill.