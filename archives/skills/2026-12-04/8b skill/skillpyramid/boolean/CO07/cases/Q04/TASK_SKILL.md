# Codeowners Path Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path by evaluating directory structure and filename patterns against predefined conditions.

## Possible Strategies
1. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
2. If not, check if the path starts with sdk/tests (condition b)
3. If not, check for generated/v2/models directories (conditions c/d/e)
4. Default to @example/core if no conditions match

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) always map to `@example/payments` (CO-co07-h10)
- Paths starting with `sdk/tests/` (condition b) map to `@example/quality` (CO-co07-h06)
- `generated` directories (condition c) do not have direct team mappings (CO-co07-h18)
- Condition a takes precedence over other conditions (CO-co07-h15)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If yes, select `@example/payments`
- Else, check if path starts with `sdk/tests/` (condition b)
- If yes, select `@example/quality`
- Else, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
- If found, select `@example/sdk-tooling`
- Else, default to `@example/core`

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones
- Generated/v2/models directories (conditions c/d/e) do not have direct team mappings
- Paths may satisfy multiple conditions but only the first matching one is used
- The presence of `generated` directories does not override condition a

Current observations and environment feedback always override this skill.