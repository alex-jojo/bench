# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Parse the file path into components and evaluate conditions in order: 
   - Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If not, check if the path starts with `sdk/tests/` (condition b)
   - If neither, check for directory components `generated`, `v2`, or `models` (conditions c/d/e)
   - Default to `@example/core` if none apply

## Retrieved Lessons
- Conditions must be evaluated in strict order: a → b → (c/d/e) → default
- The presence of `models` in the path does not override condition b if it is met
- Filename extensions (e.g., `.ts`) are irrelevant unless part of conditions c/d/e

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to `@example/payments`
- If not, check if path starts with `sdk/tests/` → assign to `@example/quality`
- If neither, check for directory components `generated`, `v2`, or `models` → assign to `@example/sdk-tooling`
- If none of the above, assign to `@example/core`

## Cautions
- Conditions must be evaluated in strict order; no overlapping conditions are allowed
- The default applies only when all conditions fail
- Filename extensions are secondary to directory structure

Current observations and environment feedback always override this skill.