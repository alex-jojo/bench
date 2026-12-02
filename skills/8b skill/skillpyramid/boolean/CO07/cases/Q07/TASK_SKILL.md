# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating directory conditions and filename patterns in order of precedence.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) - this always maps to `@example/payments`
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b) - maps to `@example/quality`
3. If neither a nor b apply, check for `generated`, `v2`, or `models` directories (conditions c/d/e) - maps to `@example/core`
4. If all else fails, use the default (filename ends with .py) - maps to `@example/core`

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` (condition a) always map to `@example/payments` regardless of nested directories or file extensions
- The presence of `generated`, `v2`, or `models` directories in `sdk/tests/` paths does not override condition a
- Paths starting with `sdk/tests/` but not meeting condition a default to `@example/quality`
- The filename ending with `.py` (condition f) only applies when no other conditions are met

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If neither, check for `generated`, `v2`, or `models` directories at any depth → if found, select `@example/core`
- If all checks fail, select `@example/core` as default

Cautions
- Condition a takes precedence over all other conditions
- Paths meeting multiple conditions use the first matching rule
- The default (condition f) only applies when no other conditions are met
- Always verify the full path structure before applying conditions

Current observations and environment feedback always override this skill.