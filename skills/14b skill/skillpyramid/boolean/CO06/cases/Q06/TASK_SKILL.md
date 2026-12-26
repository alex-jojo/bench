# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team ownership labels using a prioritized set of conditions.

## Possible Strategies
Evaluate path components in strict hierarchical order: 
1. Check for `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Check if filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-evaluation**: Conditions must be evaluated in strict priority order (a > b > c/d/e > f)
- **CO-co06-h08**: Paths starting with `sdk/tests/` map to `@example/core` unless overridden by condition a
- **CO-co06-h15**: Presence of both `generated` and `models` directories maps to `@example/core`

## Execution Checklist
1. Split path on `/` and identify filename
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign `@example/payments`
3. Else if path starts with `sdk/tests/` (condition b)
   - Assign `@example/core`
4. Else check for any occurrence of `generated`, `v2`, or `models` in directory components (conditions c/d/e)
   - If all three (`generated`, `v2`, and `models`) present → `@example/core`
   - If only one or two present → `@example/sdk-tooling`
5. Else if filename ends with `.py` (condition f)
   - Assign `@example/sdk-tooling`
6. Default to `@example/core`

## Cautions
- Condition order is critical - earlier conditions override later ones
- The `.py` file extension (condition f) is required for condition 3 to trigger
- Default team (`@example/core`) only applies when all conditions fail
- Do not assume `sdk/tests/` paths automatically map to `@example/quality` without checking earlier conditions

Current observations and environment feedback always override this skill.