# File-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on predefined conditions and retrieved lessons.

## Possible Strategies
Evaluate path components in strict order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for presence of `generated`, `v2`, or `models` (conditions c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co06-h04**: Paths starting with `sdk/tests/` map to `@example/quality`, not `@example/core`.
- **CO-co06-h12**: Test files in `sdk/tests/` may require special handling, but `@example/quality` is the default unless overridden.
- **CO-co06-h16**: Directories starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments`.
- **CO-co06-h19**: Paths with `generated` in `sdk/tests/` may map to `@example/core`, but this is only relevant if condition b is false.
- **CO-co06-h02**: Presence of `generated`, `v2`, or `.py` files maps to `@example/sdk-tooling`, but only if conditions a and b are false.

## Execution Checklist
1. **Check Condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes → Assign `@example/payments`.
   - If no → Proceed.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/quality` (per CO-co06-h04).
   - If no → Proceed.
3. **Check Conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes → Assign `@example/sdk-tooling` (per CO-co06-h02).
   - If no → Default to `@example/core`.

## Cautions
- Always evaluate conditions in strict order (a → b → c/d/e).
- Do not assume `generated` in `sdk/tests/` paths maps to `@example/core` unless condition b is false.
- `@example/core` is only the default when no other conditions apply.
- File extensions like `.py` (condition f) are not explicitly evaluated here but may influence team assignment indirectly.

Current observations and environment feedback always override this skill.