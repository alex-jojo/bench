# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for file paths by prioritizing payments module paths, then generated directories, and finally test files.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
3. If not, check for presence of `generated`, `v2`, or `models` directories anywhere in the path (conditions c/d/e) - assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above conditions match

## Retrieved Lessons
- Payments module paths (condition a) take precedence over all other conditions
- Generated directories (c) override test directories (b)
- Default behavior is `@example/core` unless overridden
- Paths with `models` directories default to `@example/core` unless explicitly under payments module

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
  - If yes → return `@example/payments`
- Check if path starts with `sdk/tests/`:
  - If yes → return `@example/quality`
- Check for presence of `generated`, `v2`, or `models` directories anywhere in the path:
  - If found → return `@example/sdk-tooling`
- If none of the above → return `@example/core`

## Cautions
- Payments module paths (condition a) explicitly override conditions c/d/e
- Ensure paths with multiple matching conditions are handled correctly
- Default behavior assumes no other specific rules apply
- Generated directories (c) take precedence over test directories (b)

Current observations and environment feedback always override this skill.