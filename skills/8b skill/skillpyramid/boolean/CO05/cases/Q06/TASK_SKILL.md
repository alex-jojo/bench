# Codeowner Team Determiner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path matches condition a (payments directory) - this takes priority
2. If not, check if the path starts with sdk/tests/ (condition b)
3. If neither, check for presence of generated/v2/models directories (conditions c/d/e)
4. Default to @example/quality if no conditions match

## Retrieved Lessons
- When a path contains a directory named `models` (condition e), the team is `@example/sdk-tooling` (CO-co05-h14)
- Paths in `sdk/tests/` with `generated` directories (condition c) map to `@example/core` (CO-co05-h18)
- Paths starting with `sdk/tests/payments/` (condition a) map to `@example/payments` (CO-co05-h04)
- Paths starting with `sdk/tests/` but not meeting condition a map to `@example/core` (CO-co05-h08)

## Execution Checklist
- Split the path into components and identify the filename
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
- If condition a is false, check if the path starts with `sdk/tests/` (condition b)
- If conditions a and b are false, check for any directory components being `generated`, `v2`, or `models` (conditions c/d/e)
- If none of the conditions apply, default to `@example/quality`

## Cautions
- Condition priority order is critical (a > b > c/d/e)
- Multiple conditions may apply but only the first true condition is used
- The presence of `models` directory (condition e) specifically maps to `@example/sdk-tooling`
- Ensure the filename ending (.py) is confirmed if needed for additional validation

Current observations and environment feedback always override this skill.