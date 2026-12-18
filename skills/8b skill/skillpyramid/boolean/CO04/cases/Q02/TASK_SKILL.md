# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and filename patterns against prioritized conditions.

## Possible Strategies
1. **Check for payments directory (condition a)**: If the path is `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for tests directory (condition b)**: If the path starts with `sdk/tests/`, assign to `@example/quality` unless overridden by `generated`, `v2`, or `models` directories.
3. **Check for generated/v2/models directories (condition c/d/e)**: If any of these directories exist at any depth, assign to `@example/sdk-tooling`.
4. **Default to quality team (condition f)**: If the filename ends with `.py`, assign to `@example/quality`.

## Retrieved Lessons
- **Condition a (payments directory)**: Prioritized over condition b. Example: `sdk/tests/payments/v1/...` maps to `@example/payments` (CO-co04-h01).
- **Condition b (tests directory)**: Maps to `@example/quality` unless overridden by `generated`, `v2`, or `models` (CO-co04-h08).
- **Condition c/d/e (generated/v2/models)**: Overrides condition b and maps to `@example/sdk-tooling` (CO-co04-h04, CO-co04-h18).
- **Condition f (.py files)**: Defaults to `@example/quality` if no other conditions apply (CO-co04-h19).

## Execution Checklist
1. **Parse the path** into directory components.
2. **Check condition a**: Is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes → `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → check for `generated`, `v2`, or `models` directories. If none found → `@example/quality`.
4. **Check condition c/d/e**: Does any directory component match `generated`, `v2`, or `models`?
   - If yes → `@example/sdk-tooling`.
5. **Default**: If no conditions match and the filename ends with `.py` → `@example/quality`.

## Cautions
- **Condition precedence**: Always evaluate conditions in order (a → b → c/d/e).
- **Overriding rules**: `generated`, `v2`, or `models` directories override condition b.
- **Filename extensions**: `.py` files default to `@example/quality` unless another condition applies.
- **Ambiguity**: Paths with nested `payments` directories may require re-evaluation of condition a.

Current observations and environment feedback always override this skill.