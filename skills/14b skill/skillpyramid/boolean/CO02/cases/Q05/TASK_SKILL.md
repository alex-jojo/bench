# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on hierarchical directory checks and prioritized conditions.

## Possible Strategies
Evaluate the file path against three ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` in any directory depth (conditions c/d/e)

## Retrieved Lessons
- **path-to-team-mapping-logic**: Conditions must be evaluated in strict order (a > b > c/d/e). Condition a overrides all others when satisfied.
- **CO-co02-h03**: Files in `sdk/tests/` with `generated` directory map to `@example/payments` due to condition a.
- **CO-co02-h17**: Presence of `v2` and `models` directories does not override condition a if satisfied.

## Execution Checklist
1. **Check Condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check Condition b**: If path starts with `sdk/tests/` but condition a is not met, assign `@example/quality`.
3. **Check Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.
4. **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Condition order is critical (a > b > c/d/e). Never evaluate conditions out of sequence.
- File extensions (like `.test.ts`) do not affect condition evaluation directly.
- The default option (`@example/core`) should only be used when all conditions fail.
- Conflicting examples in retrieved skills may reflect incorrect prior applications, not rule changes.

Current observations and environment feedback always override this skill.