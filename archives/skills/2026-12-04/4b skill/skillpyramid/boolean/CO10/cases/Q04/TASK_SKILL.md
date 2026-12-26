# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating prioritized conditions (payments directory, tests prefix, generated/models, and .py files) to select the correct team label.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (uses `payments-directory-check`).
2. If not, check if the path starts with `sdk/tests/` (maps to `@example/sdk-tooling`).
3. If not, check for `generated/models` directory.
4. If not, check for `v2` directory.
5. If not, check for `models` directory.
6. If not, check if the filename ends with `.py`.
7. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h02**: Test paths starting with `sdk/tests/` are mapped to `@example/quality`.
- **CO-co10-h10**: Paths starting with `sdk/tests/` are prioritized over `sdk/src/payments/`.
- **CO-co10-h05**: Paths starting with `sdk/src/payments/` are mapped to `@example/payments`.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For `sdk/tests/payments/v1/generated/models/test_refund.py`, the directory after `sdk/tests/` is `payments` → **Condition a is true**.
- **Assign team**: Based on condition a, the team is `@example/payments`.

## Cautions
- Conditions must be evaluated in strict order: `payments-directory-check` > `sdk/tests/` > `generated/models` > `v2` > `models` > `.py`.
- If a file path matches multiple conditions (e.g., `sdk/tests/payments/` and `generated/models`), the first true condition takes precedence.
- File extensions (e.g., `.py`) only apply if higher-priority conditions are false.
- Current observations and environment feedback always override this skill.