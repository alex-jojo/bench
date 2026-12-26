# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file in a codebase by evaluating its path against a strict order of conditions, mapping to one of four possible team labels.

## Possible Strategies
1. **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate `payments` subdirectory under `sdk/src/` or `sdk/tests/`). If true, assign `@example/payments`.
2. **Condition b**: If a fails, check if the path starts with `sdk/tests/`. If true, assign `@example/quality`.
3. **Condition c/d/e**: If b fails, check for any directory component containing `generated`, `v2`, or `models` at any depth. If true, assign `@example/sdk-tooling`.
4. **Default**: If none apply, assign `@example/core`.

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Evaluates path conditions in hierarchical order, prioritizing `a` > `b` > `c/d/e`.
- **path-based-team-assignment-logic**: Confirms strict condition evaluation order and nested directory detection for `c/d/e`.
- **CO-co01-h14**: Validates that paths starting with `sdk/src/payments/` map to `@example/payments` unless higher-priority conditions override.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign `@example/payments`.
2. **Check Condition b**: If a fails, does the path start with `sdk/tests/`?
   - If yes, assign `@example/quality`.
3. **Check Condition c/d/e**: If b fails, does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign `@example/sdk-tooling`.
4. **Default**: If none apply, assign `@example/core`.

## Cautions
- Strictly follow the evaluation order: `a` > `b` > `c/d/e` > `default`.
- The presence of `generated`, `v2`, or `models` directories does not override `a` unless `a` is false.
- File extensions (e.g., `.ts`, `.py`) are not directly evaluated unless explicitly part of a condition (e.g., `f` for `.py` files).

Current observations and environment feedback always override this skill.