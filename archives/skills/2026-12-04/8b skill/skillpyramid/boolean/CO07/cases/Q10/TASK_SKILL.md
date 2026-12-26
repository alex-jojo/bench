# Codeowners Path Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths by evaluating directory structure against predefined conditions.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path starts with `sdk/tests/payments/` (condition a)
3. If condition a is met, assign to `@example/payments` regardless of other directories
4. If condition a is not met, check for `sdk/tests/` (condition b) and assign to `@example/quality`
5. If neither a nor b apply, check for `generated`, `v2`, or `models` directories (conditions c/d/e) and assign to `@example/core`
6. If all conditions fail, use the default `@example/sdk-tooling`

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` (condition a) always map to `@example/payments` (CO-co07-h10)
- `generated`, `v2`, or `models` directories under `sdk/tests/` map to `@example/core` (CO-co07-h20)
- Condition a takes precedence over condition b (CO-co07-h15)
- File extensions like `.py` (condition f) are secondary considerations (CO-co07-h04)

## Execution Checklist
- Split the path into components: `sdk`, `tests`, `payments`, `v1`, `custom`, `models`, `test_refund.py`
- Verify condition a: `sdk/tests/payments/` is the immediate directory structure
- Confirm no conflicting conditions (c/d/e) override condition a
- Apply `@example/payments` as the team owner

## Cautions
- Condition a takes precedence over all other conditions
- Verify directory structure exactly matches `sdk/tests/payments/` without additional layers
- Avoid assuming nested directories like `v1` or `models` override condition a
- The filename extension (`.py`) is not a determining factor for team ownership

Current observations and environment feedback always override this skill.