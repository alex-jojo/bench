# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if the path matches condition a (payments directory)
2. Check if the path matches condition b (tests directory)
3. Check if any directory component matches c (generated), d (v2), or e (models) at any depth
4. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- Use priority conditions and default rules for path-based ownership determination
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false

## Execution Checklist
- Split the path into directory components
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
- Check if path starts with `sdk/tests/` → assign to @example/quality
- Check if any directory component is exactly `generated`, `v2`, or `models` → assign to @example/sdk-tooling
- If none of the above → assign to @example/core

## Cautions
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false
- Ensure path splitting is accurate and handle nested directory structures
- Filename extensions (e.g., .ts) are not part of the conditions

Current observations and environment feedback always override this skill.