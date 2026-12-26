# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path in the SDK using CODEOWNERS rules, prioritizing immediate payments directory checks, then test paths, then generated/v2/models directories.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` for @example/payments
2. If not, check if path starts with `sdk/tests/` for @example/quality
3. If not, check for presence of `generated`, `v2`, or `models` directories for @example/sdk-tooling
4. Default to @example/core if none apply

## Retrieved Lessons
- Immediate payments directory check takes precedence over all other conditions
- Paths containing `v2` in `sdk/src/` directories (like `orders/v2/`) map to @example/sdk-tooling
- Test paths with `v2`/`generated`/`models` may map to @example/quality or @example/sdk-tooling depending on context

## Execution Checklist
1. Split path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign @example/payments immediately
3. If not, check if path starts with `sdk/tests/` (condition b)
   - If true, assign @example/quality
4. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
   - If true, assign @example/sdk-tooling
5. If none apply, default to @example/core

## Cautions
- Ambiguity exists between @example/sdk-tooling and @example/quality for paths with `v2`
- Ensure immediate payments directory check is performed first
- File extensions (like .ts) are not considered in team assignment
- Default to @example/core only when no conditions apply

Current observations and environment feedback always override this skill.