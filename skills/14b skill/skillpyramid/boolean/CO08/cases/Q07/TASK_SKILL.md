# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign files to teams based on a layered decision tree of path conditions, where higher-priority rules override lower ones.

## Possible Strategies
1. **Check for immediate `payments` directory** after `sdk/src/` or `sdk/tests/` (highest priority): Assign to `@example/payments` if true.
2. **If not**, check if path starts with `sdk/tests/`: Evaluate nested conditions for `generated`, `models`, or `v2` directories.
3. **If not**, check for `generated`, `models`, or `v2` directories at any depth: Assign to `@example/sdk-tooling` for `.py` files, otherwise `@example/core` or `@example/quality`.
4. **Default to `@example/core`** for unclassified cases.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Core logic for evaluating path conditions in order, prioritizing `payments` directories immediately after `sdk/src/` or `sdk/tests/`.
- **CO-co08-h10**: Confirms that paths under `sdk/src/payments/` or `sdk/tests/payments/` directly map to `@example/payments`, overriding other conditions.
- **CO-co08-h13**: Emphasizes that `condition a` (immediate `payments` directory) takes precedence over other conditions like `v2` or `models`.

## Execution Checklist
1. **Check for `payments` directory immediately after `sdk/src/` or `sdk/tests/`**:
   - If true, assign to `@example/payments` (priority rule).
   - Example: `sdk/src/payments/...` or `sdk/tests/payments/...` → `@example/payments`.

2. **If not**, check if path starts with `sdk/tests/`:
   - If true, evaluate nested conditions for `generated`, `models`, or `v2` directories.
   - For `.py` files in `generated`/`models` → `@example/sdk-tooling`.
   - Non-`.py` files in `generated`/`models` → `@example/quality`.

3. **If not**, check for `generated`, `models`, or `v2` directories at any depth:
   - If `.py` file → `@example/sdk-tooling`.
   - Else → `@example/core` or `@example/quality` (context-dependent).

4. **Default to `@example/core`** if no conditions apply.

## Cautions
- Ensure condition evaluation order is strictly followed (`a` > `b` > `c/d/e`).
- Avoid misinterpreting nested directory structures (e.g., `payments/v1/...` still maps to `@example/payments`).
- Verify that filename extensions (e.g., `.py`) are not conflated with directory conditions unless explicitly required by nested rules.

Current observations and environment feedback always override this skill.