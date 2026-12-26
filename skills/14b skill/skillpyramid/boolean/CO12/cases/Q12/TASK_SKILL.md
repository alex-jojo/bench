# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in a repository based on CODEOWNERS rules, prioritizing specific directory patterns.

## Possible Strategies
Evaluate the file path against ordered conditions:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a).
2. If not, check if any directory component is `generated`, `v2`, or `models` at any depth (conditions c/d/e).
3. If not, check if the path starts with `sdk/tests/` (condition b).
4. If none apply, default to `@example/sdk-tooling`.

## Retrieved Lessons
- **generated-model-directory-core-assignment**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/core`. However, this only applies if condition a is false.
- **CO-co12-h16**: If the path starts with `sdk/src/payments/`, assign to `@example/payments` regardless of later components like `v2` or `models`.
- **CO-co12-h17**: Paths with `models` under `sdk/tests/` should be assigned to `@example/quality`, but this does not apply to `sdk/src/` paths.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign to `@example/payments`.
2. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes, assign to `@example/core`.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign to `@example/quality`.
4. **Default**: If none of the above, assign to `@example/sdk-tooling`.

## Cautions
- **Condition a takes precedence**: Even if `v2` or `models` are present, if the path starts with `sdk/src/payments/`, assign to `@example/payments`.
- **Avoid conflicts**: Ensure that `@example/core` is only assigned when conditions c/d/e are true and condition a is false.
- **Test paths**: For `sdk/tests/` paths, prioritize `@example/quality` unless overridden by `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.