# Determine Team Ownership from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating structured conditions in sequence, prioritizing payments module paths, then test paths, followed by specialized directories, with a default fallback.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (rule a)
2. If not, check if path starts with `sdk/tests/` (rule b)
3. If not, check for presence of `generated`, `v2`, or `models` directories (rules c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- Payments module paths (condition a) take precedence over all other conditions
- Test paths (condition b) default to `@example/quality` unless they match payments rules
- Generated directories (c), `v2` (d), or `models` (e) override test paths but only when explicitly present
- The filename extension (f) is not a determining factor for team ownership

## Execution Checklist
- Split the path by `/` to analyze components
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
  - If yes → return `@example/payments`
- If not, check if the path starts with `sdk/tests/`:
  - If yes → return `@example/quality`
- If not, check for any directory components matching `generated`, `v2`, or `models` at any depth:
  - If found → return `@example/sdk-tooling`
- If none match, return `@example/core`

## Cautions
- Assumes standard directory structure; may need adjustment for non-standard layouts
- Explicitly overrides conditions c/d/e when payments module paths are present
- Default behavior is `@example/core` unless overridden by higher-priority conditions
- The filename extension (`.py`) is not a determining factor for team ownership

Current observations and environment feedback always override this skill.