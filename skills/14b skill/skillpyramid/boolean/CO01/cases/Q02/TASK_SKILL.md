# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the repository team ownership for a file path based on a strict order of conditions, prioritizing `generated`/`models` directories and `.py` extensions for SDK tooling.

## Possible Strategies
Evaluate path components in strict order:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a)
2. Check if the path starts with `sdk/tests/` (Condition b)
3. Check for `generated`/`v2`/`models` directories and `.py` extension (Condition c/d/e + f)

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Conditions must be evaluated in strict order (a > b > c/d/e + f), and team mapping depends on exact matches.
- **path-based-team-assignment-logic**: Generated/models directories and `.py` files map to `@example/sdk-tooling` if both `models` and `.py` are present.
- **CO-co01-h10**: The presence of both `models` and `.py` in the path triggers `@example/sdk-tooling`, while partial matches (e.g., only `generated`) do not.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/quality`.
3. **Check Condition c/d/e + f**:
   - Are any of the following true:
     - `generated` and `v2` directories present (Condition c AND d)
     - `models` directory and `.py` extension (Condition e AND f)
   - If yes → Assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply → Assign `@example/core`.

## Cautions
- Avoid assuming `generated` alone implies `@example/quality` without `v2`.
- Confirm that `models` and `.py` must both be present for `@example/sdk-tooling`.
- Ensure `payments` directories are not nested under `generated`/`models` to avoid misclassification.
- Default to `@example/core` only when all conditions fail.

Current observations and environment feedback always override this skill.