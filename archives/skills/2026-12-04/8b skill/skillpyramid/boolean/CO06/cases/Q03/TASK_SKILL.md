# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if path matches payments module (a)
2. Check if path is in tests directory (b)
3. Check for generated, v2, or models directory components (c/d/e)
4. Default to core team if none of the above

## Retrieved Lessons
- Prioritize conditions a > b > c/d/e with core as default
- Conditions are evaluated in strict priority order (a > b > c/d/e)
- Default applies only if all conditions are false
- Filename extensions (e.g., .ts) are not part of the conditions

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
- If not, check if path starts with `sdk/tests/` → assign to @example/quality
- If not, check if any directory component is `generated`, `v2`, or `models` → assign to @example/sdk-tooling
- If none of the above, assign to @example/core

Current observations and environment feedback always override this skill.