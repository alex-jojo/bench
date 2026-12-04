# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b) and contains `generated`, `v2`, or `models` (conditions c/d/e) and ends with `.py` (condition f)
3. Check if the path contains `generated`, `v2`, or `models` (conditions c/d/e) and ends with `.py` (condition f)
4. Default to `@example/core` or `@example/quality` if no conditions match

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides framework for evaluating path components against ordered conditions. If condition a is met, assign to `@example/payments`. If condition b is met with generated/v2/models and `.py`, assign to `@example/core` or `@example/sdk-tooling` based on context. If condition c/d/e + f is met, assign to `@example/core`.
- **CO-co07-h03**: Indicates that paths starting with `sdk/tests/` and containing `models` with `.py` files may be assigned to `@example/payments` despite condition b.
- **CO-co07-h08**: Suggests that paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models` with `.py` files are assigned to `@example/payments`.

## Execution Checklist
1. **Split the path** into components and identify the filename.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **Check condition b**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (at any depth) and ends with `.py`, assign to `@example/payments` based on CO-co07-h08.
4. **Check condition c/d/e + f**: If the path contains `generated`, `v2`, or `models` and ends with `.py`, assign to `@example/core`.
5. **Default**: If none of the above apply, assign to `@example/core` or `@example/quality` based on context.

## Cautions
- **Condition order is critical**: Lower-level conditions must never override higher-priority conditions (e.g., `payments` module takes precedence over test-specific directories).
- **Edge Cases**: Nested directories (e.g., `sdk/tests/payments/v2/...`) still fall under `@example/payments` if condition a is met.
- **Conflicting Rules**: Some retrieved skills suggest different mappings for similar paths (e.g., `@example/payments` vs `@example/core`). Use the most recent or specific rule (e.g., CO-co07-h08) for `sdk/tests/` with `v2/models` and `.py`.

Current observations and environment feedback always override this skill.