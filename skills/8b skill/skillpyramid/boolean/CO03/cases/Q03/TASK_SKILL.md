# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. **Check for Payments Directory (Condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for Test Directories with Special Tags (Condition b and c/d/e)**: If the path starts with `sdk/tests/` and contains `generated`, `v2`, or `models`, assign to `@example/core`.
3. **Check for Special Tags (Condition c/d/e)**: If the path contains `generated`, `v2`, or `models` (but not in `sdk/tests/`), assign to `@example/sdk-tooling`.
4. **Default to Quality Team (Condition b)**: If the path starts with `sdk/tests/` but no special tags are present, assign to `@example/quality`.
5. **Default to Core Team**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **CO-co03-h04**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments`, overriding other conditions.
- **CO-co03-h02**: Paths containing `v2` may override other conditions, but this requires further validation.
- **CO-co03-h16**: Ambiguities arise when multiple conditions apply, and the evaluation order is critical.
- **sdk-team-ownership**: A structured workflow prioritizes `condition a` first, then checks for special tags in test directories, then defaults to quality or core.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → `@example/payments`.
2. **Check Condition b and c/d/e**: Does the path start with `sdk/tests/` and contain `generated`, `v2`, or `models`?
   - If yes → `@example/core`.
3. **Check Condition c/d/e**: Does the path contain `generated`, `v2`, or `models` (but not in `sdk/tests/`)? 
   - If yes → `@example/sdk-tooling`.
4. **Check Condition b**: Does the path start with `sdk/tests/` but no special tags are present?
   - If yes → `@example/quality`.
5. **Default**: If none of the above → `@example/core`.

## Cautions
- **Condition Overriding**: `v2` in the path may override other conditions (e.g., `@example/quality`), but this is not fully validated.
- **Ambiguity in Special Tags**: The presence of `generated`, `v2`, or `models` may not always align with the expected team, requiring further observations.
- **Test Directories**: Paths in `sdk/tests/` with special tags (e.g., `v2`, `models`) are prioritized over quality team defaults.
- **Filename Extensions**: `.py` or `.ts` extensions are ignored unless explicitly stated in rules.

Current observations and environment feedback always override this skill.