# Ordered Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate conditions in strict priority: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). 
2. If not, check for presence of `generated`, `v2`, or `models` at any depth (conditions c/d/e). 
3. If not, check if path starts with `sdk/tests/` (condition b). 
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Strict hierarchical evaluation of path conditions ensures precedence of condition a over other rules.
- **hierarchical-path-team-assignment**: Prioritizing condition a (payments module) ensures correct ownership for files in `sdk/tests/payments/...` regardless of deeper directory patterns.
- **CO-co01-h06**: Confirms that `sdk/tests/payments/...` paths are explicitly assigned to `@example/payments` and not overridden by `generated`/`v2`/`models` unless condition a is false.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - For `sdk/tests/payments/v2/generated/models/refund.test.ts`, this is **true**.
2. **If condition a is true**: Assign `@example/payments` and stop further checks.
3. **If condition a is false**, check for any directory component (at any depth) matching `generated`, `v2`, or `models` (conditions c/d/e).
4. **If none match**, check if path starts with `sdk/tests/` (condition b).
5. **If none match**, default to `@example/core`.

## Cautions
- **Strict Order**: Conditions must be evaluated in sequence; earlier conditions override later ones.
- **Depth-Insensitive Checks**: `generated`, `v2`, and `models` are checked at any depth, but only if condition a is false.
- **No File Extension Priority**: File extensions (e.g., `.ts`) are not explicitly evaluated unless part of condition a.

Current observations and environment feedback always override this skill.