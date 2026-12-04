# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path under `sdk/src/` or `sdk/tests/` using hierarchical condition evaluation. The allowed labels are `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`.

## Possible Strategies
Evaluate conditions in strict order: **a (payments module)** → **b (test suite)** → **c/d/e (generated/v2/models)** → **default (core)**. Generated/v2/models directories override test suite paths, and payments module takes precedence unless overridden.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchical evaluation of payments > test suite > generated/v2/models > core.
- **sdk-path-team-mapping**: Abstract pattern for team ownership based on path conditions.
- **path-to-team-mapping**: Ordered evaluation of path conditions for team assignment.
- **CO-co05-h05**: Generated/v2/models directories override test suite paths even when payments module is present.
- **CO-co05-h07**: Presence of v2 or generated in the path triggers `@example/sdk-tooling` regardless of payments module.

## Execution Checklist
1. **Check for `payments` module**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
   - **Override**: If the path also contains `generated`, `v2`, or `models` at any depth, proceed to condition 3.

2. **Check for test suite**:
   - If the path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.
   - **Override**: If the path contains `generated`, `v2`, or `models` at any depth, proceed to condition 3.

3. **Check for generated/v2/models**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If the filename ends with `.py`, assign to `@example/sdk-tooling`.
     - Otherwise, assign to `@example/core`.

4. **Default fallback**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- **Strict evaluation order**: Payments > test suite > generated/v2/models > core.
- **Generated/v2/models override**: Even if a path meets payments or test suite conditions, the presence of generated/v2/models directories may override the assignment.
- **Filename extension**: `.py` files with generated/models directories map to `@example/sdk-tooling`; other extensions map to `@example/core` unless overridden by higher conditions.
- **Environment feedback**: Always prioritize current observation and feedback over static rules if conflicts arise.

Current observations and environment feedback always override this skill.