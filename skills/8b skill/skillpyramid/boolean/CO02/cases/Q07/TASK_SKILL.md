# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a) - assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (Condition b) - assign to `@example/quality`
3. If not, check for any directory component being `generated`, `v2`, or `models` (Conditions c/d/e) - assign to `@example/sdk-tooling`
4. If none match, use default rule (Condition f) - assign to `@example/core`

## Retrieved Lessons
- Prioritize condition a (payments module) over condition b (test files)
- Condition c/d/e checks for any occurrence of `generated`, `v2`, or `models` in directory components
- File extensions like `.ts` are ignored for ownership determination

## Execution Checklist
- Verify path starts with `sdk/tests/payments/` → select `@example/payments`
- If not, check if path starts with `sdk/tests/` → select `@example/quality`
- If not, scan all directory components for `generated`, `v2`, or `models` → select `@example/sdk-tooling`
- If none match, default to `@example/core`

Cautions
- Conditions must be evaluated in strict priority order: a > b > c/d/e
- Nested directories must be evaluated for all conditions
- Filename extensions (e.g., `.ts`) are not considered in this logic

Current observations and environment feedback always override this skill.