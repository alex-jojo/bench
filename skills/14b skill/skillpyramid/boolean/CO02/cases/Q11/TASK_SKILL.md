# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code ownership assignment based on file path components and prioritized conditions

## Possible Strategies
Evaluate path components against prioritized conditions (a > b > c/d/e) to determine team ownership, with fallback to default

## Retrieved Lessons
- **path-to-team-mapping-logic**: Hierarchical file path evaluation for team assignment based on prioritized conditions (a > b > c/d/e)
- **CO-co02-h17**: Presence of `v2` and `models` directories may override condition a in some cases
- **CO-co02-h01**: Presence of `models` directory can override condition a and assign to `@example/sdk-tooling`
- **CO-co02-h02**: Condition a (payments directory directly under sdk/src or sdk/tests) takes precedence over other conditions
- **CO-co02-h03**: Paths starting with `sdk/tests/` and containing `generated` map to `@example/payments`
- **CO-co02-h12**: Presence of `v2` directory can map to `@example/payments` even without explicit `payments` directory

## Execution Checklist
1. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` (this takes precedence over all other conditions)
2. **Check Condition b**: If the path starts with `sdk/tests/` but does not satisfy condition a, assign `@example/quality`
3. **Check Conditions c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (at any depth), or if the file ends with `.py`, assign `@example/sdk-tooling`
4. **Default**: If none of the above conditions apply, assign `@example/core`

## Cautions
- Filenames ending in `.ts` may not trigger Python-specific conditions
- Custom directory names may require special handling
- Multiple matching conditions must be resolved by prioritization order
- Presence of `models` or `v2` directories may override condition a in some cases (as seen in CO-co02-h17 and CO-co02-h01)

Current observations and environment feedback always override this skill.