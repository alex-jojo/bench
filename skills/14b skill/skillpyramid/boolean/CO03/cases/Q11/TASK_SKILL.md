# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on prioritized conditions in the @example namespace.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. If path starts with `sdk/tests/`, check for `generated`, `v2`, or `models` directories and `.py` extension
3. If no match, default to `@example/core`

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize condition evaluation order (a > b > c/d/e/f)
- **ordered-path-team-assignment**: Use explicit condition checks in strict sequence
- **CO-co03-h19**: Files with `generated` directories at any depth are explicitly assigned to `@example/sdk-tooling`

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → Assign `@example/payments`

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → Proceed to sub-check:
     - **Check conditions c/d/e/f**: Does the path contain `generated`, `v2`, or `models` directories **and** end with `.py`?  
       - If yes → Assign `@example/sdk-tooling`
       - If no → Assign `@example/quality`

3. **Default**: If none of the above conditions are met → Assign `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e/f)
- `@example/payments` takes precedence over all other conditions
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met

Current observations and environment feedback always override this skill.