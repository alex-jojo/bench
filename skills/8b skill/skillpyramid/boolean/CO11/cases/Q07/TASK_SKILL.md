# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions to determine the correct team.

## Possible Strategies
1. Check if the path meets condition a (payments directory immediately after sdk/src/sdk/tests)
2. Check if the path meets condition b (starts with sdk/tests)
3. Check if any directory components match generated/v2/models (condition c/d/e)
4. Default to filename pattern (condition f) if all previous conditions fail

## Retrieved Lessons
- When a path starts with `sdk/src/payments/` (condition a), the team is always `@example/payments` regardless of deeper directories like `v2`, `custom`, or `codecs` (from CO-co11-h04 and CO-co11-h14).
- Conditions are evaluated in order, with condition a taking precedence over all other conditions (from framework cautions).
- The presence of `v2` or `models` directories does not override condition a when it is met (from CO-co11-h14).

## Execution Checklist
- Split the path into components and identify the filename
- Check if the path starts with `sdk/src/payments/` (condition a)
- If condition a is met, assign `@example/payments`
- If not, check if the path starts with `sdk/tests/` (condition b)
- If not, check for any directory components being `generated`, `v2`, or `models` (conditions c/d/e)
- If none of the above, check if the filename ends with `.py` (condition f)
- Default to `@example/core` if no conditions are met

## Cautions
- Condition a takes precedence over all other conditions
- Filename patterns (condition f) only apply when no directory-based conditions are met
- Multiple directory components (generated/v2/models) do not override condition a

Current observations and environment feedback always override this skill.