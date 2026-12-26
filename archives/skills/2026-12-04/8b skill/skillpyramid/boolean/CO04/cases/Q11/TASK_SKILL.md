# Team Assignment Rule

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on a priority list of directory and filename conditions.

## Possible Strategies
1. Check if path matches payments directory (a)
2. Check if path starts with tests directory (b)
3. Check for generated/v2/models directories (c/d/e)
4. Use default policy if no conditions match

## Retrieved Lessons
- Uses hierarchical priority of path conditions to determine team ownership
- Conditions are evaluated in strict priority order
- Filename extensions (e.g., `.py`) are not considered unless explicitly tied to a condition
- Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by the priority order

## Execution Checklist
- Split path on `/` and identify directory components
- Check condition a: If path starts with `sdk/tests/payments/` or `sdk/src/payments/`, assign `@example/payments`
- Check condition b: If path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign `@example/quality`
- Check condition c/d/e: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`
- If none of the above, assign `@example/core`

## Cautions
- Conditions must be evaluated in strict order
- Default policy applies only when no conditions match
- Filename extensions are not considered unless explicitly tied to a condition

Current observations and environment feedback always override this skill.