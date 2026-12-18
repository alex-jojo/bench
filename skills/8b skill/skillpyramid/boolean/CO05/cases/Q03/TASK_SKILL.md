# File Ownership Determination by Path Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating conditions in priority order against the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) - maps to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) - maps to `@example/quality`
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` (condition a) map to `@example/payments` (confirmed by multiple observations)
- Paths starting with `sdk/tests/` but not containing `payments/` (condition b) map to `@example/quality`
- `models` directories (condition e) map to `@example/sdk-tooling` but only when conditions a/b are not met
- Default to `@example/core` when no conditions a/b/c/d/e are met

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check for `generated`, `v2`, or `models` directories at any depth
- If none match, default to `@example/core`

## Cautions
- Condition a (payments directory) takes priority over condition b (tests root)
- Version directories (v1/v2) and generated directories require careful evaluation
- Ensure no other conditions (c/d/e) are met before defaulting to core
- The filename extension (.ts in this case) does not affect ownership determination

Current observations and environment feedback always override this skill.