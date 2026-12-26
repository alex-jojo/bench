# Determine Team by File Path

This skill identifies the correct team for a file path based on specific directory and filename rules. The agent must evaluate conditions in order and apply the first valid rule.

## Purpose
Determine the team ownership of a file based on its path, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (team: `@example/payments`).
2. If not, check if the path starts with `sdk/tests/` (team: `@example/quality`).
3. If neither, check for the presence of `generated`, `v2`, or `models` directories.
4. If none of the above, default to `@example/core` if the filename ends with `.py`.

## Retrieved Lessons
- **CO-co10-h14**: Prioritizes `sdk/src/payments/` over `sdk/tests/`.
- **CO-co10-h10**: Assigns `@example/quality` if the path starts with `sdk/tests/`.
- **CO-co10-h06**: Uses `v2` directory to determine `@example/sdk-tooling` when `payments` is absent.
- **CO-co10-h09**: Evaluates `generated`, `v2`, and `models` directories in order.

## Execution Checklist
- **Check if the path starts with `sdk/src/payments/`**: If true, assign `@example/payments`.
- **Else, check if the path starts with `sdk/tests/`**: If true, assign `@example/quality`.
- **Else, check for `generated` directory**: If true, assign `@example/sdk-tooling`.
- **Else, check for `v2` directory**: If true, assign `@example/sdk-tooling`.
- **Else, check for `models` directory**: If true, assign `@example/sdk-tooling`.
- **Else, check if filename ends with `.py`**: If true, assign `@example/core`.
- **Else, default to `@example/core`**.

## Cautions
- Ensure conditions are evaluated in order (a → b → c → d → e → f).
- Avoid assuming team labels without explicit path rules.
- The `v2` and `models` directories may overlap with other conditions, so prioritize `sdk/src/payments/` and `sdk/tests/` first.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination unless specified by the `f` condition.