# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a)
2. If not, check if the path starts with `sdk/tests/` (Condition b)
3. If not, check for any directory component being `generated`, `v2`, or `models` (Conditions c/d/e)
4. Default to `@example/core` if none of the above conditions match

## Retrieved Lessons
- Prioritize condition a (payments directory) over condition b (tests prefix) and c/d/e (generated/v2/models directories)
- Evaluate all directory components for conditions c/d/e at any depth in the path
- The filename extension (e.g., `.ts`) is irrelevant to team ownership decisions

## Execution Checklist
- Verify the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to `@example/payments`
- If not, check if the path starts with `sdk/tests/` → assign to `@example/quality`
- If not, check if any directory component is `generated`, `v2`, or `models` → assign to `@example/sdk-tooling`
- If none of the above, assign to `@example/core`

## Cautions
- Conditions are evaluated in strict priority order: a > b > c/d/e
- Ensure all directory components are evaluated for conditions c/d/e even if the path contains unexpected components
- File extensions (e.g., `.ts`) are explicitly ignored in this logic

Current observations and environment feedback always override this skill.