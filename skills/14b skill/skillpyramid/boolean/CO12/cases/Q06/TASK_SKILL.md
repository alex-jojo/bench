# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on CODEOWNERS policy rules, prioritizing specific directory patterns.

## Possible Strategies
Evaluate path components in strict order: 
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check for any directory component of `generated`, `v2`, or `models` at any depth (conditions c/d/e)
3. Check if the path starts with `sdk/tests/` (condition b)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Paths containing `generated`, `v2`, or `models` at any depth are assigned to `@example/core`, but only if they do not match earlier conditions.
- **CO-co12-h16**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to `@example/payments`, overriding other conditions like `models` or `generated`.
- **CO-co12-h17**: Paths starting with `sdk/tests/` and containing `models` are assigned to `@example/quality`, but this does not apply to `sdk/src/` paths.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign to `@example/payments` (priority rule).
2. **Check for generated/v2/models**: Does the path contain any directory component of `generated`, `v2`, or `models` at any depth?
   - If yes, assign to `@example/core`.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign to `@example/quality`.
4. **Default**: If none apply, assign to `@example/core`.

## Cautions
- Always evaluate conditions in strict order: condition a first, then generated/v2/models, then tests.
- Filenames ending in `.ts` (not `.py`) do not affect condition evaluation.
- The default team `@example/core` is only used when no conditions match.
- Do not assume `generated` directories override `payments` paths; condition a takes precedence.

Current observations and environment feedback always override this skill.