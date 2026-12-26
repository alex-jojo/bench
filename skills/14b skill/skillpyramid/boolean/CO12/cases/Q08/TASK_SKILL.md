# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on CODEOWNERS policy rules by evaluating directory structure and component patterns.

## Possible Strategies
Evaluate path components in order of precedence: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
3. Check if the path starts with `sdk/tests/` (condition b)

## Retrieved Lessons
- **generated-model-directory-core-assignment**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/core` unless overridden by higher-priority conditions.
- **CO-co12-h17**: Test files in `payments` directories may require special handling, but condition a takes precedence.
- **CO-co12-h16**: Directories like `v2` or `models` do not override condition a when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **yes**, assign to `@example/payments` and stop further checks.
   - If **no**, proceed.
2. **Check conditions c/d/e**: Does the path contain any directory component of `generated`, `v2`, or `models` at any depth?
   - If **yes**, assign to `@example/core` and stop further checks.
   - If **no**, proceed.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign to `@example/quality`.
   - If **no**, default to `@example/core`.

## Cautions
- Strictly follow the evaluation order: a → c/d/e → b. Do not skip conditions based on filename or deeper components.
- Avoid conflating directory structure with file extensions (e.g., `.ts` or `.py`).
- Ensure that condition a is evaluated first and overrides other conditions when true.

Current observations and environment feedback always override this skill.