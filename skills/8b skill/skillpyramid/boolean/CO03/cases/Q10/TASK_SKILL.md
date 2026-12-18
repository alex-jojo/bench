# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. **Check for Payments Directory (Condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for Test Directories with Special Tags (Condition b + c/d/e)**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core`.
3. **Check for Special Tags (Condition c/d/e)**: If the path contains `generated`, `v2`, or `models` but does not meet the above criteria, assign to `@example/sdk-tooling`.
4. **Check for Test Directories (Condition b)**: If the path starts with `sdk/tests/` but does not meet previous criteria, assign to `@example/quality`.
5. **Default**: If none of the above apply, assign to `@example/core`.

## Retrieved Lessons
- **Condition a (Payments Directory)**: Directly maps to `@example/payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`).
- **Condition b + c/d/e (Test Directories with Special Tags)**: Paths starting with `sdk/tests/` and containing `generated`, `v2`, or `models` are assigned to `@example/core`.
- **Condition c/d/e (Special Tags)**: If `generated`, `v2`, or `models` appear in the path but not in the context of `sdk/tests/`, assign to `@example/sdk-tooling`.
- **Condition b (Test Directories)**: Paths starting with `sdk/tests/` but not meeting other criteria are assigned to `@example/quality`.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If **yes**, label as `@example/payments`.
2. **Check Condition b + c/d/e**: Does the path start with `sdk/tests/` and contain `generated`, `v2`, or `models`?  
   - If **yes**, label as `@example/core`.
3. **Check Condition c/d/e**: Does the path contain `generated`, `v2`, or `models` (but not in the context of `sdk/tests/payments/`)?  
   - If **yes**, label as `@example/sdk-tooling`.
4. **Check Condition b**: Does the path start with `sdk/tests/` but not meet previous criteria?  
   - If **yes**, label as `@example/quality`.
5. **Default**: If none of the above apply, label as `@example/core`.

## Cautions
- **Ambiguity in Condition Priority**: Conflicts may arise if multiple conditions apply (e.g., `v2` in `sdk/tests/` could map to `@example/quality` or `@example/core`). Always prioritize the first true condition in the evaluation order.
- **Unresolved Mapping**: The presence of `generated`, `v2`, or `models` in paths not meeting `a` or `b` may require further validation to ensure correct team assignment.
- **Test Files with Special Tags**: Paths like `sdk/tests/orders/v2/...` may map to `@example/core` despite containing `v2`, overriding potential `@example/quality` assumptions.

Current observations and environment feedback always override this skill.