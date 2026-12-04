# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a strict hierarchical order, where earlier conditions override later ones.

## Possible Strategies
Evaluate the file path against prioritized conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If neither, scan for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritized evaluation of directory patterns ensures `@example/payments` takes precedence over `@example/quality` when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`.
- **path-to-team-mapping-evaluation**: Confirms the strict order of conditions (a > b > c/d/e) and the override rules for `sdk/tests/` paths.
- **CO-co02-h10**: Emphasizes that `@example/quality` is only assigned if condition b is true *and* condition a is false (e.g., paths like `sdk/tests/orders/...`).
- **CO-co02-h13**: Validates that `@example/payments` is assigned when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`, regardless of deeper components.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign `@example/quality`.
3. **Check conditions c/d/e**: Does any directory component (at any depth) match `generated`, `v2`, or `models`?
   - If yes, assign `@example/sdk-tooling`.
4. **Default**: Assign `@example/core`.

## Cautions
- **Evaluation Order**: Conditions must be checked in strict order (a > b > c/d/e). Earlier matches override later ones.
- **`payments` Specificity**: Only the immediate subdirectory of `sdk/src/` or `sdk/tests/` named `payments` triggers condition a. Deeper `payments` directories are ignored.
- **`sdk/tests/` Paths**: These paths map to `@example/quality` *only if* condition a is false (e.g., `sdk/tests/orders/...`).
- **Generated/Tooling Directories**: `generated`, `v2`, or `models` at any depth override other conditions *except* when condition a is true.

Current observations and environment feedback always override this skill.