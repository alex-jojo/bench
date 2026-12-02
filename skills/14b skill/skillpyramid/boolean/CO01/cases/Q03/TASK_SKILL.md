# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign ownership of a file path to a team by evaluating directory structure and filename components in a predefined order of conditions, ensuring consistent team labeling across the codebase.

## Possible Strategies
Evaluate the file path in strict hierarchical order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`.
2. If not, check for any occurrence of `generated`, `v2`, or `models` in the path.
3. If neither, default to `@example/core`.

## Retrieved Lessons
- **ordered-hierarchical-path-team-assignment**: Strict hierarchical evaluation of path components.
- **hierarchical-path-team-assignment**: Ordered priority for path condition checks.
- **CO-co01-h02**: Recognition of `generated`, `v2`, or `models` directories in path evaluation.

## Execution Checklist
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
   - Example: `sdk/src/payments/v1/generated/models/refund.ts` → `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign `@example/quality`.
   - Example: `sdk/tests/orders/v2/models/` → `@example/quality`.
3. **Check Condition c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
   - Example: `sdk/src/orders/v2/generated/models/` → `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.
   - Example: `sdk/src/orders/v1/custom/codecs/` → `@example/core`.

## Cautions
- Ensure evaluation order strictly follows condition hierarchy; earlier conditions override later ones.
- Avoid conflating filename extensions with directory markers.
- The presence of `generated`, `v2`, or `models` does not override condition a if it is met.

Current observations and environment feedback always override this skill.