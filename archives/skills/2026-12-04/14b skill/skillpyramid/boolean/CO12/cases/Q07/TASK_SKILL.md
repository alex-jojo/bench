# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct CODEOWNERS team label based on path components and predefined conditions.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check if any of `generated`, `v2`, or `models` directories exist at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- CO-co12-h17: Presence of `models` directory overrides `payments` module assignment
- CO-co12-h19: Files with `generated`, `v2`, or `models` directories map to `@example/core`
- CO-co12-h08: `sdk/tests/` paths with generated/test infrastructure map to `@example/core`

## Execution Checklist
1. Split the file path into components
2. Check condition a: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes, check if any of `generated`, `v2`, or `models` exist at any depth
   - If such directories exist, override condition a and assign `@example/core` (per CO-co12-h17/h19)
3. If condition a is not met, check condition b: Does the path start with `sdk/tests/`?
   - If yes, check for `generated`, `v2`, or `models` (per CO-co12-h08)
4. If neither a nor b apply, check for presence of `generated`, `v2`, or `models` at any depth
   - Assign `@example/core` if found (per CO-co12-h19)
5. If no conditions apply, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Later `payments` directories in the path should be ignored after initial match
- `@example/core` is the default for files with `generated`, `v2`, or `models` directories
- Do not assume `.py` files (condition f) affect team assignment unless explicitly stated

Current observations and environment feedback always override this skill.