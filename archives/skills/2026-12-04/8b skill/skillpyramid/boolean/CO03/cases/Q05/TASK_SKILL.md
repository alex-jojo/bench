# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. If condition a is met, assign to `@example/payments`
4. If not, check if the path starts with `sdk/tests/` (condition b)
5. If condition b is met, assign to `@example/quality`
6. If neither a nor b apply, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
7. If any of c/d/e are met, assign to `@example/sdk-tooling`
8. If none of the above, check if the filename ends with `.py` (condition f)
9. If condition f is met, assign to `@example/core`

## Retrieved Lessons
- sdk-team-ownership-rules (applies ordered conditions to path components)
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- No directory or file name assumptions beyond explicit patterns
- Overrides only occur when higher-priority conditions are met

## Execution Checklist
- Verify path starts with `sdk/tests/payments/` → assign to `@example/payments`
- If not, check if path starts with `sdk/tests/` → assign to `@example/quality`
- If neither, scan path components for `generated`, `v2`, or `models` → assign to `@example/sdk-tooling`
- If none found, check filename extension → assign to `@example/core` if ends with `.py`

## Cautions
- Assumes directory structure follows documented patterns
- May fail if paths use unconventional nesting
- Conditions must be evaluated in strict order
- Filename extensions are only checked if all directory conditions fail

Current observations and environment feedback always override this skill.