# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label to a file path based on structured conditions and default fallbacks.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
3. If condition a is true, assign to @example/payments
4. If condition a is false, check if the path starts with sdk/tests (condition b)
5. If condition b is true, assign to @example/quality
6. If conditions a and b are false, check for generated/v2/models directories at any depth (conditions c/d/e)
7. If any of c/d/e are true, assign to @example/sdk-tooling
8. If none of the above, use default assignment to @example/core

## Retrieved Lessons
- Priority order: condition a > condition b > conditions c/d/e
- Directory components for c/d/e can appear at any depth in the path
- Filename extensions (like .py) are irrelevant to the conditions

## Execution Checklist
- Split the path into components using `/` as the delimiter
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If condition a is true, select @example/payments
- If condition a is false, check if the path starts with `sdk/tests/` (condition b)
- If condition b is true, select @example/quality
- If conditions a and b are false, scan all directory components for `generated`, `v2`, or `models` (conditions c/d/e)
- If any of c/d/e are found, select @example/sdk-tooling
- If none of the conditions are met, select @example/core as the default

## Cautions
- Conditions are evaluated in strict priority order (a > b > c/d/e)
- The presence of `models` in the path (like in `models/refund.py`) does not override condition a
- Ensure the path splitting correctly handles slashes and filename extensions
- Verify condition order strictly follows a > b > c/d/e

Current observations and environment feedback always override this skill.