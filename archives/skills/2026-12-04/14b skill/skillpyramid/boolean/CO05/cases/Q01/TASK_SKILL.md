# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path components in strict order: payments module > test suite > generated/v2/models directories > default core team.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchy for payments > test suite > generated/v2/models > core
- **sdk-path-team-mapping**: Abstract pattern for determining team ownership based on path conditions
- **path-to-team-mapping**: Ordered evaluation of path conditions for team assignment

## Execution Checklist
1. **Check for payments module**:
   - If directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`
   - Current path: `sdk/src/orders/v2/...` → does not match

2. **Check for test suite**:
   - If path starts with `sdk/tests/` (but not under `payments`), assign to `@example/quality`
   - Current path: `sdk/src/...` → does not match

3. **Check for generated/v2/models**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If filename ends with `.py`, assign to `@example/sdk-tooling`
     - Otherwise, assign to `@example/core`
   - Current path: Contains `v2` in `orders/v2/...` and filename ends with `.py` → assign to `@example/sdk-tooling`

4. **Default fallback**:
   - If none of the above apply, assign to `@example/core`

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c/d/e > core)
- Default to core only when no other conditions match
- Verify directory depth for generated, v2, and models components

Current observations and environment feedback always override this skill.