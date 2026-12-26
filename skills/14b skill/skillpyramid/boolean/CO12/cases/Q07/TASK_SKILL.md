# Codeowner Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file path based on the CODEOWNERS policy using directory structure analysis.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (condition c/d/e)
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Assign paths with `generated`, `v2`, or `models` directories to `@example/core` if they are evaluated before condition a.
- **CO-co12-h16**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` should be assigned to `@example/payments` regardless of later components.
- **CO-co12-h17**: If a path starts with `sdk/tests/` and contains `models`, assign to `@example/quality` instead of `@example/payments`.

## Execution Checklist
1. Split the file path into components and identify the filename
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`:
   - If true, assign to `@example/payments`
3. If not, check if the path starts with `sdk/tests/`:
   - If true, assign to `@example/quality`
4. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth:
   - If true, assign to `@example/core`
5. If none of the above conditions are met, default to `@example/core`

## Cautions
- Always evaluate conditions in the specified order (a → b → c/d/e)
- The presence of `generated`, `v2`, or `models` directories only affects the assignment if condition a and b are false
- Default to `@example/core` for unclassified paths
- Avoid assuming `@example/payments` for paths under `sdk/src/payments/` if other conditions are present

Current observations and environment feedback always override this skill.