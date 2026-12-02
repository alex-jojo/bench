# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label to a file path based on structured conditions and default fallbacks.

## Possible Strategies
1. Parse the file path into directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
3. If not, check if the path starts with `sdk/tests/` → assign to @example/quality
4. If not, check if any directory component is `models` at any depth → assign to @example/sdk-tooling
5. If none of the above, assign to @example/core

## Retrieved Lessons
- Use priority conditions (a > b > e) with default fallback as described in team-ownership-rules
- The presence of `models` directory (condition e) takes precedence over `sdk/tests` (condition b) only when condition b is false

## Execution Checklist
- Verify the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → select @example/payments
- If not, check if the path starts with `sdk/tests/` → select @example/quality
- If not, check if any directory component is `models` at any depth → select @example/sdk-tooling
- If none of the above, select @example/core

## Cautions
- Conditions are evaluated in strict priority order (a > b > e)
- Default applies only if all conditions are false
- Filename extensions (e.g., .ts) are not part of the conditions
- Ensure the path is split correctly into directory components before evaluation

Current observations and environment feedback always override this skill.