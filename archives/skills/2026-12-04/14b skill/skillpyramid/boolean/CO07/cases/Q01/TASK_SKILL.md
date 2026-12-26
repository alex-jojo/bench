# Hierarchical Codeowners Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file path in a monorepo by evaluating conditions in a strict order: payments module priority, test-specific directories, and generated/models + .py files. The default fallback is used if none apply.

## Possible Strategies
1. **Check for Payments Module**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` (condition a).
2. **Evaluate Test-Specific Directories**: If the path starts with `sdk/tests/` (condition b), check for `generated`, `v2`, or `models` directories (conditions c/d/e). If found, assign to `@example/core` or `@example/sdk-tooling` based on context.
3. **Check for Generated/Models + .py**: If the path contains `generated`, `v2`, or `models` (conditions c/d/e) and ends with `.py` (condition f), assign to `@example/core`.
4. **Default Fallback**: If none of the above apply, assign to `@example/quality` for test files or `@example/core` for unclassified files.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Uses ordered condition evaluation for path-based team assignment. If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core`.
- **CO-co07-h18**: Files with `generated` and `.py` extensions should map to `@example/core`, overriding other conditions.
- **CO-co07-h08**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/payments` (though this may conflict with other rules).
- **CO-co07-h02**: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by other conditions.

## Execution Checklist
1. **Split the Path**: Break the file path into components.
2. **Check Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **Check Condition b**: If the path starts with `sdk/tests/`, proceed to check for `generated`, `v2`, or `models` directories (conditions c/d/e).
4. **Check Conditions c/d/e**: If any of `generated`, `v2`, or `models` are present at any depth, assign to `@example/core` (based on `CO-co07-h18`).
5. **Check Filename Extension**: If the filename ends with `.py` (condition f), this reinforces the assignment to `@example/core`.
6. **Default Assignment**: If none of the above apply, assign to `@example/quality` for test files or `@example/core` for other unclassified files.

## Cautions
- **Condition Order is Critical**: Lower-level conditions (e.g., `generated`/`models`) must never override higher-priority conditions (e.g., `payments` module).
- **Edge Cases**: Nested directories (e.g., `sdk/tests/payments/v2/...`) still fall under `@example/payments` if condition a is met.
- **Filename Extensions**: `.py` files in non-test contexts (e.g., `sdk/src/core/models/file.py`) may map to `@example/core` or `@example/payments` depending on directory structure.
- **Conflicting Rules**: Some retrieved skills suggest different mappings for `sdk/tests/` paths with `generated`/`models` (e.g., `@example/core` vs. `@example/payments`). The agent should prioritize the most recent or most specific rule, but this may require additional feedback to resolve.

Current observations and environment feedback always override this skill.