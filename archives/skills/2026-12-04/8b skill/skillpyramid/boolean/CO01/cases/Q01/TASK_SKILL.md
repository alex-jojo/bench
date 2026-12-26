# Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`
2. If condition a is not met, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e) - assign to `@example/core`
3. If neither a nor c/d/e apply, check if path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
4. Default to `@example/core` if none of the above conditions are met

## Retrieved Lessons
- Prioritized condition evaluation: a → c/d/e → b → default
- Generated/v2/models directories can appear at any depth in the path
- Filename extensions (.py) are only relevant for condition f (not applicable here)

## Execution Checklist
- Split the path into components and identify the filename
- Check condition a first: does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
- If yes, assign to `@example/payments`
- If no, check if any directory component is `generated`, `v2`, or `models` (at any depth)
- If yes, assign to `@example/core`
- If no, check if path starts with `sdk/tests/`
- If yes, assign to `@example/quality`
- If none apply, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict priority order
- Generated/v2/models directories can appear at any depth in the path
- Filename extensions (.py) are only relevant for condition f (not applicable here)
- The presence of `v2` or `models` in the path does not override condition a if it applies

Current observations and environment feedback always override this skill.