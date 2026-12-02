# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label to a file path based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
4. If none of the above, use the filename extension as default (condition f)

## Retrieved Lessons
- Prioritize checking for 'payments' directories first as they directly map to the payments team
- The presence of 'models' directories indicates SDK tooling ownership
- Always follow the ordered condition evaluation to ensure correct mapping

## Execution Checklist
- Parse the file path into directory components
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If condition a is true, assign to `@example/payments`
- If condition a is false, check if the path starts with `sdk/tests/` (condition b)
- If condition b is true, assign to `@example/quality`
- If conditions a and b are false, check for presence of `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
- If any of c/d/e are true, assign to `@example/sdk-tooling`
- If all previous conditions are false, check if the filename ends with `.py` (condition f)
- If condition f is true, assign to `@example/core`

## Cautions
- Assumes directory structure follows specified patterns
- May fail with unconventional paths that don't match known patterns
- Always follow the ordered condition evaluation to ensure correct mapping
- The presence of 'models' directories indicates SDK tooling ownership

Current observations and environment feedback always override this skill.