# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on the CODEOWNERS policy, prioritizing conditions in a specific order.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If the path starts with `sdk/tests/` (condition b), check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) and the filename ends with `.py` (condition f). If true, assign `@example/sdk-tooling`. If not, assign `@example/quality`.
3. If none of the above, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) and the filename ends with `.py` (condition f). If true, assign `@example/sdk-tooling`. Otherwise, default to `@example/core`.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize checking for specific directory patterns in order.
- **ordered-path-team-assignment**: Use a prioritized evaluation of path components.
- **CO-co03-h07**: Consider custom subdirectories and model-related paths.

## Execution Checklist
1. **Check Condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`? 
   - If yes → Assign `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes → Proceed to check if any directory component is `generated`, `v2`, or `models` AND the filename ends with `.py`.
     - If both are true → Assign `@example/sdk-tooling`.
     - If only the path starts with `sdk/tests/` → Assign `@example/quality`.
3. **Check Condition c/d/e and f**: If condition b was false, check if any directory component is `generated`, `v2`, or `models` AND the filename ends with `.py`.
   - If true → Assign `@example/sdk-tooling`.
   - If false → Assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in the correct order (a > b > c/d/e/f).
- Avoid conflating directory depth with ownership rules.
- Verify that generated directories at any depth are properly handled.
- The presence of `generated`, `v2`, or `models` directories only influences assignments when combined with `.py` files.

Current observations and environment feedback always override this skill.