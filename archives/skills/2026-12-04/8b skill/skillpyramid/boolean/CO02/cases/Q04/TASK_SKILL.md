# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK files into code ownership teams using prioritized directory structure rules.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
2. Check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a) - assign to `@example/payments`
3. Check for `generated`, `v2`, or `models` directories (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize test directories (`sdk/tests/`) over payments directories
- Payments directories override generated/v2/models directories
- Filename extensions (e.g., `.py`) are irrelevant to team assignment
- Nested directories are evaluated for conditions at any depth

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check if payments directory exists immediately after `sdk/src/` or `sdk/tests/` (condition a)
- If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Ensure directory components are checked at all depths (not just immediate parent)
- Verify that filename extensions are ignored for team assignment

Current observations and environment feedback always override this skill.