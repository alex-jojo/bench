# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label to a file path based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
2. If not, check if the path starts with `sdk/tests/` → assign to @example/quality
3. If not, check if any directory component is `generated`, `v2`, or `models` at any depth → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Retrieved Lessons
- Priority conditions (a-e) and default mapping from team-ownership-rules
- Conditions are evaluated in strict priority order (a > b > c)
- Default applies only if all conditions are false
- Filename extensions (e.g., .py) are not part of the conditions

## Execution Checklist
- Split the path into components: ["sdk", "tests", "orders", "v2", "custom", "models", "dispatch.test.ts"]
- Check condition a: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`? No
- Check condition b: Does the path start with `sdk/tests/`? Yes → Assign to @example/quality
- Validate team assignment aligns with priority order

## Cautions
- Paths with multiple matching conditions may require deeper analysis of directory hierarchy
- Conditions are evaluated in strict priority order (a > b > c)
- Filename extensions (e.g., .py) are not part of the conditions

Current observations and environment feedback always override this skill.