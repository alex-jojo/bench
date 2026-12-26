# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on structured evaluation of directory components and filename patterns.

## Possible Strategies
Evaluate path components in order: check for payments directory (condition a), then test structure (condition b), then generated/models/v2 directories (condition c/d/e). Assign to appropriate team based on first matching condition.

## Retrieved Lessons
- **CO-co09-h07**: Test files with `generated`, `v2`, or `models` directories map to `@example/quality` if they start with `sdk/tests/`.
- **CO-co09-h14**: Paths starting with `sdk/tests/` map to `@example/quality` by default.
- **CO-co09-h12**: Paths starting with `sdk/tests/` and containing `generated`, `models`, or `v2` directories with `.py` files map to `@example/sdk-tooling`.

## Execution Checklist
1. **Check Condition a**: Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`? If yes, assign to `@example/payments`.
2. **Check Condition b**: Does the path start with `sdk/tests/`? If yes, assign to `@example/quality` (unless overridden by later conditions).
3. **Check Condition c/d/e**: Does the path contain any of `generated`, `v2`, or `models` directories at any depth? If yes, and if filename ends with `.py`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Strictly follow condition evaluation order: a → b → c/d/e.
- Avoid assuming team mappings not explicitly defined in rules.
- If path starts with `sdk/tests/` and contains `generated`, `models`, or `v2`, prioritize `@example/quality` unless filename ends with `.py` (which may trigger `@example/sdk-tooling` based on historical feedback).

Current observations and environment feedback always override this skill.