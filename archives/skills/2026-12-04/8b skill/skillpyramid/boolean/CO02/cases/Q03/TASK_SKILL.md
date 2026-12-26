# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. Check if payments directory follows `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. Check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories
- Payments directories override generated/v2/models directories
- Evaluate conditions in strict order with no exceptions

## Execution Checklist
- Check if path starts with `sdk/tests/` - if yes, select `@example/quality`
- If not, check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` - if yes, select `@example/payments`
- If not, check for any directory component being `generated`, `v2`, or `models` at any depth - if found, select `@example/sdk-tooling`
- If none of the above, select `@example/core` as default

## Cautions
- Conditions must be evaluated in exact order - earlier conditions override later ones
- Nested directories require checking all levels for `generated`, `v2`, or `models` components
- Filename extensions (e.g., `.py`) are irrelevant to team assignment

Current observations and environment feedback always override this skill.