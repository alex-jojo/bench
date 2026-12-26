# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in an SDK repository based on hierarchical path conditions with precedence rules.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (highest priority).
2. If not, check if the path starts with `sdk/tests/` and evaluate nested conditions.
3. If not, check for `generated`, `models`, or `v2` directories at any depth.
4. Default to `@example/core` if no conditions match.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize checking for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/`. This is the strongest signal for the `@example/payments` team.
- **payments-module-generated-models-to-quality**: Files with `generated`, `models`, or `v2` directories (excluding `.py` files) in the payments module should be assigned to `@example/quality`.
- **CO-co08-h10**: Paths starting with `sdk/tests/payments/` map to `@example/payments` regardless of other conditions like `generated` or `models`.

## Execution Checklist
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/`:
   - If true, assign to `@example/payments`.
   - Example: `sdk/src/payments/...` or `sdk/tests/payments/...`

2. **If not**, check if the path starts with `sdk/tests/`:
   - If true, evaluate nested conditions:
     - If the path contains `generated`, `models`, or `v2` directories at any depth, assign to `@example/quality` if the file is not a `.py` file.
     - If the file ends with `.py`, assign to `@example/sdk-tooling`.

3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:
   - If the file ends with `.py`, assign to `@example/sdk-tooling`.
   - If not, assign to `@example/core`.

4. **Default to `@example/core`** for unclassified cases.

## Cautions
- Always prioritize condition a (immediate `payments` directory) over other conditions.
- The presence of `generated`, `models`, or `v2` directories does not override the `payments` module determination.
- `.py` files in `generated`/`models` contexts should be assigned to `@example/sdk-tooling` unless in `sdk/tests/` paths.

Current observations and environment feedback always override this skill.