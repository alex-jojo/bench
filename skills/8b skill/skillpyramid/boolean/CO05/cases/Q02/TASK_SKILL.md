# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a changed file by evaluating its path against a prioritized set of conditions.

## Possible Strategies
1. **Check Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **Check Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign `@example/core`.

## Retrieved Lessons
- **Condition b** (path starts with `sdk/tests/`) maps to `@example/quality` and overrides other conditions. 
- **Condition c/d/e** (directories `generated`, `v2`, or `models`) map to `@example/sdk-tooling` but are only evaluated if earlier conditions fail.
- **Default** (`@example/core`) applies when no conditions are met.

## Execution Checklist
- **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → `@example/payments`.
- **Check Condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality`.
- **Check Condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - If yes → `@example/sdk-tooling`.
- **Default**: If no conditions are met → `@example/core`.

## Cautions
- **Condition precedence**: Always evaluate conditions in the order `a → b → c/d/e`. 
- **Ambiguity**: If a path satisfies multiple conditions (e.g., `sdk/tests/v2/models/`), condition `b` takes priority. 
- **Edge Cases**: Verify that nested directories (e.g., `sdk/tests/v2/generated/`) are correctly evaluated for `generated` or `v2`.

Current observations and environment feedback always override this skill.