# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership team for a file path based on predefined conditions in the CODEOWNERS policy

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If neither, check for presence of `generated`, `v2`, or `models` directories (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`. This takes precedence over all other conditions.
- **CO-co04-h03**: Confirms `@example/quality` for `sdk/tests/` paths that do **not** satisfy condition a.
- **CO-co04-h19**: Maps `generated`, `v2`, or `models` directories (with or without `.py` files) to `@example/sdk-tooling` when condition a is false.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign `@example/payments` immediately
   - If no → Proceed
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign `@example/quality` (unless condition a was already true)
   - If no → Proceed
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` directories at any depth?
   - If yes → Assign `@example/sdk-tooling`
   - If no → Proceed
4. **Default**: Assign `@example/core`

## Cautions
- **Strict evaluation order**: Condition a must be checked first, as it overrides all other conditions.
- **Ignore filename content**: File extensions (e.g., `.ts`, `.py`) and deeper directory names (e.g., `refund.test.ts`) are irrelevant if condition a is satisfied.
- **Nested directories**: Conditions c/d/e apply to any depth, not just immediate parent directories.

Current observations and environment feedback always override this skill.