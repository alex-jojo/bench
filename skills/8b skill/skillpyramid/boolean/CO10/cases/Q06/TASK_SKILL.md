# SDK Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and filename patterns against predefined conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- Prioritize directory structure over filename patterns for team assignment.
- Generated/v2/models directories at any depth trigger `@example/sdk-tooling`.
- Conditions are evaluated in strict order, with the first match determining the outcome.

## Execution Checklist
- Split the path into components and identify the filename.
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
  - If yes, select `@example/payments`.
- If not, check if the path starts with `sdk/tests/`:
  - If yes, select `@example/quality`.
- If neither, scan all directory components for `generated`, `v2`, or `models`:
  - If found, select `@example/sdk-tooling`.
- If no matching directories, default to `@example/core`.

## Cautions
- Conditions are evaluated in the order a → b → c/d/e → default.
- Generated/v2/models directories at any depth override later conditions.
- Filename extensions (e.g., `.py`) are only considered if all prior conditions fail.

Current observations and environment feedback always override this skill.