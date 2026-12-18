# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a) - assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (Condition b) - assign to `@example/quality`
3. If neither a nor b apply, check for any directory component being `generated`, `v2`, or `models` (Conditions c/d/e) - assign to `@example/sdk-tooling`
4. If all previous conditions fail, assign to `@example/core` (Default)

## Retrieved Lessons
- Uses prioritized conditions (a > b > c/d/e) to map path components to team labels
- Evaluates all directory components at any depth for conditions c/d/e
- Explicitly ignores file extensions (e.g., `.ts`, `.py`) for ownership determination

## Execution Checklist
- Verify path starts with `sdk/tests/payments/` → assign `@example/payments`
- If not, check if path starts with `sdk/tests/` → assign `@example/quality`
- If neither, scan all directories for `generated`, `v2`, or `models` → assign `@example/sdk-tooling`
- If none found, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order: a > b > c/d/e
- Ensure directory components are parsed correctly (e.g., `v2` in `payments/v2/` satisfies condition a)
- File extensions like `.ts` are explicitly ignored in ownership logic

Current observations and environment feedback always override this skill.