# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
2. If not, check if path starts with `sdk/tests/` → assign to @example/quality
3. If not, check for `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
4. If none match, use default @example/core

## Retrieved Lessons
- Apply priority conditions (a, b, c, d, e) in sequence with a default fallback
- Conditions are evaluated in strict priority order (a > b > c > d > e)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check for `generated`, `v2`, or `models` at any depth (condition c)
- If none match, use default label @example/core

## Cautions
- Conditions are evaluated in strict priority order (a > b > c > d > e)
- Default applies only if all conditions are false
- Filename extensions (e.g., .py) are not part of the conditions

Current observations and environment feedback always override this skill.