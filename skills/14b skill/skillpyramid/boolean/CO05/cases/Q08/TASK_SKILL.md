# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path components against ordered conditions (payments > test-suite > generated/models > core) using strict hierarchy and fact-based checks.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchical evaluation of path components (payments module > test suite > generated/v2/models).
- **sdk-path-team-mapping**: Abstract pattern for team assignment based on path structure (generated/v2/models with .py files map to sdk-tooling).
- **path-to-team-mapping**: Ordered condition evaluation for directory structure analysis (generated/v2/models override test suite paths).
- **CO-co05-h16**: Confirms generated/models in `sdk/tests/` with `.test.ts` files map to `@example/quality`, but `.py` files with generated/models map to `@example/sdk-tooling`.
- **CO-co05-h07**: Confirms presence of `v2` or `generated` in the path overrides `payments` module mapping.
- **CO-co05-h05**: Confirms generated/v2 directories take precedence over payments/test-suite conditions.

## Execution Checklist
1. **Check for `payments` module**:
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.

2. **Check for test suite**:
   - If the path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.

3. **Check for generated/v2/models**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If the filename ends with `.py`, assign to `@example/sdk-tooling`.
     - Otherwise, assign to `@example/core`.

4. **Default fallback**:
   - If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c/d/e > core).
- Avoid assuming team mappings not explicitly defined in rules.
- Handle default case when no conditions match.
- Generated/v2/models directories override test suite paths.
- `.py` files with generated/models directories map to `@example/sdk-tooling`, not `@example/quality`.

Current observations and environment feedback always override this skill.