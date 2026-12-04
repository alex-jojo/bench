# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on repository-specific rules involving directory structure and filename patterns.

## Possible Strategies
Evaluate path components in order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any directory is `generated`, `v2`, or `models` (conditions c, d, e)

## Retrieved Lessons
- **CO-co12-h10**: Paths starting with `sdk/tests/` typically map to `@example/sdk-tooling`, but this can be overridden by deeper directory patterns.
- **CO-co12-h17**: Presence of `models` directory overrides `payments` condition when both are present.
- **CO-co12-h08**: When `sdk/tests/` is present and any of `generated`, `v2`, or `models` are present, assign to `@example/core`.
- **CO-co12-h19**: Files with `generated`, `v2`, or `models` directories should be assigned to `@example/core` regardless of other conditions.

## Execution Checklist
1. Split the file path into components and identify the filename
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
   - If true, assign to `@example/payments`
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b)
   - If true, check for presence of `generated`, `v2`, or `models` directories at any depth
     - If found, assign to `@example/core`
     - If not found, assign to `@example/sdk-tooling`
4. If condition b is false, check for presence of `generated`, `v2`, or `models` directories at any depth
   - If found, assign to `@example/core`
5. If none of the conditions apply, default to `@example/quality`

## Cautions
- Strictly follow the order: a → b → c (generated, v2, models)
- `@example/core` takes precedence when any of `generated`, `v2`, or `models` are present, even if the path starts with `sdk/tests/`
- Default to `@example/quality` only when all conditions fail
- Ensure that directory checks are performed at any depth, not just immediate parents

Current observations and environment feedback always override this skill.