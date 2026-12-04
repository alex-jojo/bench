# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a code repository based on path patterns and predefined conditions.

## Possible Strategies
Evaluate path patterns against ordered conditions: 
1. Check if the path matches the payments module pattern (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none of the conditions are met

## Retrieved Lessons
- **CO-co06-h16**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` regardless of deeper subdirectories or file extensions.
- **CO-co06-h04**: Paths starting with `sdk/tests/` (but not satisfying condition a) map to `@example/quality`.
- **CO-co06-h12**: Test suite paths with `v2` may map to `@example/payments` under certain conditions, but this requires validation.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If true, assign `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/` but not satisfy condition a?
   - If true, assign `@example/quality`.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If true, assign `@example/sdk-tooling`.
4. **Default**: If none of the above, assign `@example/core`.

## Cautions
- Strictly follow the order of conditions: a → b → c/d/e → default.
- The presence of `generated`, `v2`, or `models` at any depth triggers condition 3.
- The default case (`@example/core`) is only used when none of the conditions a, b, or c/d/e are met.

Current observations and environment feedback always override this skill.