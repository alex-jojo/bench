# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on a strict hierarchical evaluation of path conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component containing `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. If not, check if the filename ends with `.py` (condition f)
5. Default to `@example/core` if none apply

## Retrieved Lessons
- From CO-co01-h14: Paths starting with `sdk/tests/payments/` map directly to `@example/payments` regardless of other components
- From CO-co01-h10: Conditions must be evaluated in strict order with no backtracking
- From CO-co01-h02: Condition a takes precedence even if other components like `generated` or `models` exist

## Execution Checklist
1. Split the path on `/` and identify the filename
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign `@example/payments`
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b)
   - If true, assign `@example/quality`
4. If condition b is false, check for any directory component containing:
   - `generated` (condition c)
   - `v2` (condition d)
   - `models` (condition e)
   - If any of these are present, check for additional conditions:
     - If both `generated` and `v2` are present, assign `@example/quality`
     - If both `models` and `.py` are present, assign `@example/sdk-tooling`
5. If none of the above conditions apply, assign `@example/core`

## Cautions
- Strictly follow the evaluation order: a > b > c/d/e > f
- Condition a overrides all other conditions if true
- Directory components for c/d/e can appear at any depth
- The presence of `payments` later in the path does not affect condition a evaluation
- Default to `@example/core` only when no conditions match

Current observations and environment feedback always override this skill.