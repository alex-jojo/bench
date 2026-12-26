# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify code ownership based on hierarchical file path patterns and prioritized conditions.

## Possible Strategies
Evaluate file paths using prioritized conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if the path starts with `sdk/tests/`
3. Check for `generated`, `v2`, `models` directories or `.py` files

## Retrieved Lessons
- **path-to-team-mapping-logic**: Conditions must be evaluated in strict order (a > b > c/d/e/f)
- **CO-co02-h03**: Paths in `sdk/tests/` with `generated` map to `@example/quality`
- **CO-co02-h11**: `sdk/tests/` paths with `generated`/`v2`/`models` map to `@example/quality`

## Execution Checklist
1. **Check Condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - If yes → Assign `@example/payments`
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/quality`
3. **Check Conditions c/d/e/f**: Does any directory component equal `generated`, `v2`, or `models` (at any depth)? Does the file end with `.py`?
   - If yes → Assign `@example/sdk-tooling`
4. **Default**: If none apply → Assign `@example/core`

## Cautions
- Condition order is critical: a > b > c/d/e/f
- `@example/core` is fallback for unclassified paths
- Generated directories at any depth trigger specific rules
- Conflicting historical examples suggest potential rule exceptions

Current observations and environment feedback always override this skill.