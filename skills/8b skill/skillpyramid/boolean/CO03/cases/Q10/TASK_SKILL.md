# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Parse the file path into components and identify the filename
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. Check if the path starts with `sdk/tests/` (condition b)
4. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
5. Check if the filename ends with `.py` (condition f)
6. Apply default rule if no conditions match

## Retrieved Lessons
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- The team assignment is determined by the first matching condition
- The `sdk/tests/` prefix directly maps to `@example/quality` team

## Execution Checklist
- Verify path starts with `sdk/tests/` → assign to `@example/quality`
- If not, check for `generated`, `v2`, or `models` directories → assign to `@example/sdk-tooling`
- If not, check filename suffix → assign to `@example/core`
- If none match, use default rule (filename ends with .py)

## Cautions
- Conditions are evaluated in strict order; higher-priority conditions override lower ones
- Do not assume directory structures beyond explicit patterns in the path
- The `v2` and `models` directories in the path do not override the `sdk/tests/` prefix

Current observations and environment feedback always override this skill.