# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path matches condition a (payments directory)
2. Check if the path matches condition b (tests directory)
3. Check if the path contains generated/v2/models directories
4. Use default if none of the above conditions apply

## Retrieved Lessons
- Condition a checks if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` and assigns to `@example/payments`.
- Condition b checks if the path starts with `sdk/tests/` and assigns to `@example/quality` if no earlier conditions matched.
- Conditions c/d/e check for any directory component being `generated`, `v2`, or `models` and assign to `@example/sdk-tooling` if no earlier conditions matched.
- The default assigns to `@example/core` when no conditions are met.

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- Else, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- Else, check if any directory component is `generated`, `v2`, or `models` → if yes, select `@example/sdk-tooling`
- Else, select `@example/core`

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default
- The default applies only when all conditions fail
- Filename extensions are irrelevant unless part of conditions c/d/e
Current observations and environment feedback always override this skill.