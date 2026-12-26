# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on the repository's CODEOWNERS policy using prioritized conditions.

## Possible Strategies
1. Evaluate the file path against prioritized conditions (a > b > c/d/e/f).
2. Use the presence of `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/` (condition a) to assign `@example/payments`.
3. If condition a is not met, check if the path starts with `sdk/tests/` (condition b) for `@example/quality`.
4. If neither a nor b applies, check for any directory component `generated`, `v2`, or `models` (conditions c/d/e) or `.py` filename (condition f) for `@example/sdk-tooling`.
5. Default to `@example/core` if none of the above conditions apply.

## Retrieved Lessons
- **path-to-team-mapping-logic**: Hierarchical evaluation of file paths for team assignment, prioritizing explicit module declarations over generated code or general Python files.
- **CO-co02-h17**: Custom models directory analysis for team assignment, where presence of `models` and `v2` can override `payments` condition.
- **CO-co02-h03**: V1 directory handling in path evaluation, emphasizing that `generated` directory in `sdk/tests/` maps to `@example/payments`.

## Execution Checklist
1. **Check Condition a**: Split the path on `/`. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. This overrides all other conditions.
2. **Check Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **Check Conditions c/d/e/f**: If any directory component is `generated`, `v2`, or `models` (at any depth) or the filename ends with `.py`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign `@example/core`.

## Cautions
- Avoid assuming team ownership based on filename alone (e.g., `.py` files may be part of `@example/sdk-tooling` but not override `payments` if condition a is met).
- Prioritize explicit module declarations (condition a) over inferred patterns unless overridden by specific rules (e.g., presence of `models` in certain contexts).
- Verify that directory checks are applied at any depth in the path, not just immediate parents.

Current observations and environment feedback always override this skill.