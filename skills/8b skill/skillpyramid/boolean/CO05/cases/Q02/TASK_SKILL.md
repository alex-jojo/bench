# Codeowner Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against priority conditions to select the correct CODEOWNERS team.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e**: If any directory is `generated`, `v2`, or `models`, assign to `@example/core` or `@example/sdk-tooling` based on priority.
4. **Default**: If none apply, use the default rule (e.g., `@example/core` for `generated`).

## Retrieved Lessons
- **CO-co05-h10** and **CO-co05-h04**: Paths starting with `sdk/tests/payments/` (condition a) are owned by `@example/payments`, overriding condition b.
- **CO-co05-h17**: Paths starting with `sdk/tests/` (condition b) are owned by `@example/quality` unless condition a applies.
- **CO-co05-h18**: Paths containing `generated` (condition c) are owned by `@example/core`.
- **CO-co05-h09**: Paths with `generated` and in `sdk/tests/` may map to `@example/payments` if condition a is not met, but this is ambiguous.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/tests/payments/`?  
  - If yes → `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality` (unless condition a applies).
- **Check condition c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
  - If yes → `@example/core` (for `generated`) or `@example/sdk-tooling` (for `v2`/`models`).
- **Default**: If none apply → Use `@example/core` for `generated` or other fallback rules.

## Cautions
- **Condition priority**: Condition a > b > c/d/e. Conflicts are resolved by priority order.
- **Ambiguity**: Paths with multiple conditions (e.g., `sdk/tests/payments/v2/generated/...`) may require re-evaluation.
- **Unresolved cases**: No explicit rules for `v2` or `models` outside `generated` directories.

Current observations and environment feedback always override this skill.