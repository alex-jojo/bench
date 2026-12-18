# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **Check condition (c/d/e)**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: If none of the above, assign `@example/core` (filename ends with `.py`).

## Retrieved Lessons
- **CO-co03-h04**: Paths starting with `sdk/src/payments/` (condition a) are always labeled `@example/payments`, overriding other conditions.
- **CO-co03-h02**: Paths containing `v2` (condition d) may be labeled `@example/quality` in some cases, but this conflicts with condition (c/d/e) mapping.
- **CO-co03-h16**: Paths with `generated` or `v2` directories (condition c/d) may still be labeled `@example/payments` if condition a is satisfied, indicating potential exceptions.

## Execution Checklist
1. **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → `@example/payments` (highest priority).
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → `@example/quality` (second priority).
3. **Check condition (c/d/e)**: Does the path contain `generated`, `v2`, or `models`?  
   - If yes → `@example/sdk-tooling` (third priority).
4. **Default**: If none of the above, and the filename ends with `.py` → `@example/core`.

## Cautions
- **Condition priority**: Condition a takes precedence over all others, even if `v2` or `generated` directories are present.
- **Ambiguity**: Paths with `v2` may be labeled `@example/quality` in some cases, but this is not consistent across all examples.
- **Generated directories**: Paths with `generated` or `models` may still belong to `@example/payments` if condition a is satisfied.

Current observations and environment feedback always override this skill.