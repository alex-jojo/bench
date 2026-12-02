# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on a priority list of directory and filename conditions.

## Possible Strategies
1. Check if the path matches payments directory (a)
2. Check if the path starts with tests directory (b)
3. Check for generated/v2/models directory components (c/d/e)
4. Use default if no conditions apply

## Retrieved Lessons
- Prioritize checking for payments directory (a) first, then tests directory (b), followed by generated/v2/models (c/d/e) as lower priority conditions.
- The presence of v2 or models directories does not override tests directory conditions when evaluated in order.

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If neither, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions are evaluated in strict priority order; default applies only when all conditions fail
- Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by the priority order
- Filename extensions are not considered unless explicitly tied to a condition

Current observations and environment feedback always override this skill.