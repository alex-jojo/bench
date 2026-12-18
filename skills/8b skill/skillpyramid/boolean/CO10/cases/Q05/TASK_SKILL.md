# SDK Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and path components against ordered conditions to assign the correct team from [@example/payments, @example/quality, @example/sdk-tooling, @example/core].

## Possible Strategies
1. Check if path matches `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If condition a fails, check if path starts with `sdk/tests/` (condition b) → assign to `@example/quality`
3. If conditions a/b fail, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above conditions apply

## Retrieved Lessons
- Condition a takes precedence over condition b even if path starts with `sdk/tests/`
- Generated/v2/models directories at any depth trigger `@example/sdk-tooling`
- Filename patterns (e.g. `.py`) are irrelevant for team assignment

## Execution Checklist
- Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? → If yes, select `@example/payments`
- Does the path start with `sdk/tests/` but not match condition a? → If yes, select `@example/quality`
- Does any directory component equal `generated`, `v2`, or `models` (at any depth)? → If yes, select `@example/sdk-tooling`
- If none of the above conditions apply → Select `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e)
- The default option only applies when all conditions fail
- Do not use filename patterns (e.g. `.py`) for team determination

Current observations and environment feedback always override this skill.