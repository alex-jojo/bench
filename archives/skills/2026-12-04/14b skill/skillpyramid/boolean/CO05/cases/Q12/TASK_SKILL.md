# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate conditions in strict order: payments module (a) > test suite (b) > generated/v2/models with .py (c/d/e) > core (default). Use the first matching condition.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Evaluates conditions in strict hierarchy (payments > test suite > generated/v2/models > core)
- **sdk-path-team-mapping**: Abstract pattern for determining team ownership based on hierarchical path conditions
- **path-to-team-mapping**: Ordered evaluation of path conditions to assign team ownership based on directory structure and file type

## Execution Checklist
1. **Check for payments module (a)**: 
   - Split path on `/`. The directory immediately after `sdk/src/` or `sdk/tests/` must be exactly `payments`.
   - If true, assign `@example/payments`.

2. **Check for test suite (b)**:
   - If path starts with `sdk/tests/` but not under `payments`, assign `@example/quality`.

3. **Check for generated/v2/models with .py (c/d/e)**:
   - If any directory component is `generated`, `v2`, or `models` at any depth **and** filename ends with `.py`, assign `@example/sdk-tooling`.
   - If only directories match but no `.py`, assign `@example/core`.

4. **Default fallback**:
   - If none of the above apply, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a > b > c/d/e > core.
- Generated/v2/models directories override test suite paths if they appear in the path.
- `.py` files with generated/models directories map to sdk-tooling, not core.
- Core is fallback only when no other conditions apply.

Current observations and environment feedback always override this skill.