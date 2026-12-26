# Determine SDK File Owner

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team responsible for a changed file in the SDK based on directory structure and CODEOWNERS policy.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (highest priority)
2. Check if the path starts with `sdk/tests/` (second priority)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (third priority)
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize immediate payments directory check for SDK paths (check-immediate-payments-directory)
- Use shared payments check first for test files with generated/v2/models (CO-co10-h10)
- Consider v2/models directories in SDK src paths for team assignment (CO-co10-h02)

## Execution Checklist
1. Split the file path on `/` to identify directory components
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - If true, assign `@example/payments` immediately
   - Ignore deeper components and file extensions
3. If not, check if the path starts with `sdk/tests/`:
   - If true, assign `@example/quality` (unless overridden by payments check)
4. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth:
   - If found in `sdk/src/` paths, assign `@example/sdk-tooling`
5. If none of the above conditions apply, default to `@example/core`

## Cautions
- Default to `@example/core` only when no conditions match
- Ensure directory checks consider any depth, not just immediate parent
- Handle `.ts` files as non-Python files (condition f is not used in this case)
- The presence of `v2` and `models` in `sdk/src/` paths maps to `@example/sdk-tooling`

Current observations and environment feedback always override this skill.