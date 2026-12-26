# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-to-team-assignment**: Prioritized evaluation of directory patterns with strict condition order (a > b > c/d/e > default)
- **CO-co11-h07**: Confirmed that `@example/core` may be assigned to paths with `sdk/tests/` and `v2`/`models` components
- **CO-co11-h15**: Demonstrated that presence of `generated`, `v2`, or `models` in `sdk/src/payments/` paths may override condition a

## Execution Checklist
1. Split the file path into components: `["sdk", "src", "payments", "v2", "custom", "models", "refund.py"]`
2. Check condition a: 
   - Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - ✅ Yes (`sdk/src/payments/`)
3. If condition a is true, assign `@example/payments` immediately
4. If condition a is false, check condition b:
   - Does the path start with `sdk/tests/`?
   - ❌ No
5. If condition b is true, assign `@example/quality`
6. If condition b is false, check for any directory component containing `generated`, `v2`, or `models`:
   - ✅ Contains `v2` and `models`
7. If condition c/d/e is true, assign `@example/sdk-tooling`
8. If none of the above, assign `@example/core` by default

## Cautions
- Condition a takes precedence over all other conditions when true
- The presence of `v2`/`models` in `sdk/src/payments/` paths may override condition a (as seen in CO-co11-h15)
- The default assignment to `@example/core` only applies when no other conditions match
- File extensions (`.py`) are not evaluated as standalone conditions

Current observations and environment feedback always override this skill.