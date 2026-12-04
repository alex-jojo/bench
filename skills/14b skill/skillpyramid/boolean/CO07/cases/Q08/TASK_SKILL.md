# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
1. **Check for Payments Module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Evaluate Test-Specific Directories**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core` or `@example/sdk-tooling` based on context.
3. **Check for Generated/Models + .py**: If the path contains `generated`, `v2`, or `models` and ends with `.py`, assign to `@example/core`.
4. **Default Fallback**: If none of the above apply, assign to `@example/quality` (for test files) or `@example/core` (for unclassified files).

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides a framework for condition-based team assignment, emphasizing the order of condition evaluation.
- **CO-co07-h12**: Indicates that `.py` files in `sdk/tests/` are assigned to `@example/core`.
- **CO-co07-h18**: Suggests that `generated` directories with `.py` files map to `@example/core`, and `v2` directories might relate to `@example/sdk-tooling`.
- **CO-co07-h17**: Highlights that `sdk/tests/payments/` paths take precedence over other conditions.
- **CO-co07-h02**: Shows that `sdk/tests/` paths without other conditions map to `@example/quality`.
- **CO-co07-h08**: Indicates that `sdk/tests/` paths with `v2` or `models` map to `@example/payments`.

## Execution Checklist
1. **Check for Payments Module**:
   - If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.

2. **Check for Test-Specific Directories**:
   - If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, assign to `@example/core` or `@example/sdk-tooling` based on context.

3. **Check for Generated/Models + .py**:
   - If the path contains `generated`, `v2`, or `models` at any depth and ends with `.py`, assign to `@example/core`.

4. **Default Fallback**:
   - If none of the above apply, assign to `@example/core` for unclassified files or `@example/quality` for test files.

## Cautions
- **Condition Order is Critical**: Lower-level conditions (e.g., `generated`, `models`) must never override higher-priority conditions (e.g., `payments` module).
- **Edge Cases**: Nested directories (e.g., `sdk/tests/payments/v2/...`) still fall under `@example/payments` if condition a is met.
- **File Type Specificity**: `.py` files in non-test contexts may map to `@example/core` or `@example/payments` depending on directory structure.
- **Test Files**: Files in `sdk/tests/` with `.py` extensions are prioritized for `@example/core`, while other extensions may require further evaluation.

Current observations and environment feedback always override this skill.