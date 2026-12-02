# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating prioritized conditions (payments directory, tests prefix, generated/v2/models components) to map to the correct team.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
2. If condition b is false, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If neither condition a nor b is met, evaluate for `generated`, `v2`, or `models` directories (conditions c, d, e). If any are true, assign `@example/quality`.
4. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h02**: Prioritizes `sdk/tests/` paths for `@example/quality` when no higher-priority conditions apply.
- **CO-co10-h14**: Uses `payments-directory-check` for `sdk/src/payments/` paths to determine `@example/payments`.
- **CO-co10-h05**: Ensures `payments` directory check precedes `tests` prefix evaluation to avoid conflicts.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/tests/payments/`? If yes, assign `@example/payments`.
- **Check condition b**: If condition a is false, does the path start with `sdk/tests/`? If yes, assign `@example/sdk-tooling`.
- **Check conditions c, d, e**: If neither a nor b is true, does the path contain `generated`, `v2`, or `models` directories? If yes, assign `@example/quality`.
- **Default**: If none of the above, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → default).
- File extensions (e.g., `.py`) do not influence team determination.
- Ensure `sdk/tests/payments/` paths are not conflated with `sdk/tests/` paths.
- Always override default if higher-priority conditions are met.