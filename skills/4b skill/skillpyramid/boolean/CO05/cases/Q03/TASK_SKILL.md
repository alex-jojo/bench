# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory) first, as it has the highest priority.
2. If condition a is not met, check condition b (path starts with sdk/tests/).
3. If neither a nor b are met, check for directories matching c (generated), d (v2), or e (models).
4. If none of the conditions are met, use the default team.

## Retrieved Lessons
- Condition a (payments directory) takes precedence over other conditions.
- Paths under sdk/tests/payments/ are directly assigned to @example/payments.
- "generated" and "models" directories do not override condition a.
- Filename extensions (e.g., .test.ts) are only relevant for condition f.

## Execution Checklist
- Check if the path starts with "sdk/tests/" and the directory immediately after is "payments" (condition a).
- If condition a is true, assign to @example/payments.
- If condition a is false, check if the path starts with "sdk/tests/" (condition b).
- If condition b is true, assign to @example/quality.
- If neither a nor b are true, check for directories "generated", "v2", or "models" at any depth.
- If none of the conditions are met, assign to @example/core.

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default).
- Ensure directory checks are case-sensitive and follow the specified rules.
- Filename extensions only affect condition f (not team assignment).
- Current observations and environment feedback always override this skill.