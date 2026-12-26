# Ordered Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate path conditions in strict order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (but not under `payments`) (condition b).
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (condition c/d/e).
4. Default to `@example/core` if none of the above apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Provides the hierarchical evaluation framework for path conditions.
- **hierarchical-path-team-assignment**: Establishes the ordered priority for path-based team assignment.
- **CO-co01-h02**: Demonstrates that `generated`, `v2`, or `models` directories take precedence over `.py` files if conditions are structured differently.
- **CO-co01-h06**: Confirms that paths starting with `sdk/tests/` are assigned to `@example/quality` unless overridden by deeper directory rules.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` but not under `payments`, assign `@example/quality`.
3. **Check Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order; earlier conditions override later ones.
- Avoid assuming team mappings not explicitly defined in the rules.
- Handle nested directory structures correctly, especially when `generated`, `v2`, or `models` appear at any depth.
- If a path contains both `payments` and `generated` directories, prioritize `payments` unless the rules explicitly override it.

Current observations and environment feedback always override this skill.