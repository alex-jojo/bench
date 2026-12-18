# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename patterns using ordered conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- Use hierarchical directory checks with priority ordering (payments directory > tests prefix > model/generated/v2 directories).
- Split paths into components and apply pattern matching for directory analysis.
- Filename extensions (e.g., `.py`, `.ts`) only affect the default rule.

## Execution Checklist
- Split the path into components and identify the filename.
- Check if the path matches `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
- If not, check if the path starts with `sdk/tests/` (condition b).
- If neither, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).
- If none of the above, default to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → default).
- `generated`, `v2`, and `models` directories can appear at any depth in the path.
- Filename extensions (e.g., `.py`, `.ts`) do not directly affect team assignment unless specified in conditions.

Current observations and environment feedback always override this skill.