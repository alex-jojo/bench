# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) → map to `@example/quality`
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a) → map to `@example/payments`
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) → map to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above conditions apply

## Retrieved Lessons
- Paths starting with `sdk/tests/` (condition b) map to `@example/quality` (CO-co05-h17)
- Paths with `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a) map to `@example/payments` (CO-co05-h04)
- Paths containing `generated`, `v2`, or `models` directories (conditions c/d/e) map to `@example/sdk-tooling` (sdk-tooling-payments)
- Default mapping to `@example/core` when none of the conditions apply (CO-co05-h02)

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - Yes → Team: `@example/payments`
   - No → Proceed to next condition

2. **Check condition b**: Does the path start with `sdk/tests/`?
   - Yes → Team: `@example/quality`
   - No → Proceed to next condition

3. **Check conditions c/d/e**: Are there any directories named `generated`, `v2`, or `models` at any depth?
   - Yes → Team: `@example/sdk-tooling`
   - No → Proceed to default

4. **Default**: If none of the conditions apply, use `@example/core`

## Cautions
- Condition a takes precedence over condition b
- `generated`, `v2`, and `models` directories do not override condition a
- Filename extensions (e.g. `.ts`) are irrelevant to team mapping
- The default (`@example/core`) is only used when none of the conditions are met

Current observations and environment feedback always override this skill.