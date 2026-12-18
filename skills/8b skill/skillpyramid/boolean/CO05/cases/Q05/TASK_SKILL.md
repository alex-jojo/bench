# Codeowners Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating directory structure and filename patterns against predefined rules.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
3. If condition a is met, assign to `@example/payments`
4. If condition a is not met, check if the path starts with `sdk/tests/` (condition b)
5. If condition b is met, assign to `@example/quality`
6. If conditions a/b are not met, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
7. If any of c/d/e are met, assign to `@example/sdk-tooling`
8. If none of the conditions are met, default to `@example/core`

## Retrieved Lessons
- Paths meeting condition a (payments directory) are owned by `@example/payments` (CO-co05-h10, CO-co05-h04)
- Paths starting with `sdk/tests/` (condition b) are owned by `@example/quality` (CO-co05-h17, CO-co05-h10)
- Paths containing `models` directory (condition e) are owned by `@example/sdk-tooling` (CO-co05-h14)
- Default team for paths not meeting any conditions is `@example/core` (CO-co05-h20)

## Execution Checklist
- Split the path into components: sdk, src, payments, v2, generated, models, refund.ts
- Check if the directory immediately after `sdk/src/` is `payments` → Yes (condition a met)
- Assign team `@example/payments` as condition a takes precedence over other conditions

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Generated/v2/models directories only trigger their conditions if earlier conditions (a/b) are not met
- Filename extensions (.py) are only relevant for condition f which is not applicable here

Current observations and environment feedback always override this skill.