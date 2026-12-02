# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating directory structure against predefined rules, prioritizing "payments" directory under `sdk/src/` before checking other criteria.

## Possible Strategies
1. Check if the file path starts with `sdk/src/payments/` (payments-directory-check)
2. If not, check if the path starts with `sdk/tests/` (CO-co10-h02)
3. If not, check for `generated`, `v2`, or `models` directories
4. If not, check if the filename ends with `.py` (f)
5. Default to `@example/core` if none of the conditions are met

## Retrieved Lessons
- **payments-directory-check**: Prioritizes `sdk/src/payments/` paths for `@example/payments` team
- **CO-co10-h01**: Maps `sdk/src/payments/` paths to `@example/payments` directly
- **CO-co10-h20**: Uses payments-directory-check for `sdk/src/payments/` paths
- **CO-co10-h02**: Handles `sdk/tests/` paths for `@example/quality` team

## Execution Checklist
- [CHECK] Does the path start with `sdk/src/payments/`? (e.g., `sdk/src/payments/v1/generated/models/refund.ts`)
  - If yes: Assign `@example/payments`
- [CHECK] If not, does the path start with `sdk/tests/`? (e.g., `sdk/tests/payments/v1/generated/models/refund.ts`)
  - If yes: Assign `@example/sdk-tooling`
- [CHECK] If not, does the path contain a `generated` directory? (e.g., `sdk/src/payments/v2/generated/models/refund.ts`)
  - If yes: Assign `@example/sdk-tooling`
- [CHECK] If not, does the path contain a `v2` directory? (e.g., `sdk/src/payments/v2/models/refund.ts`)
  - If yes: Assign `@example/sdk-tooling`
- [CHECK] If not, does the path contain a `models` directory? (e.g., `sdk/src/payments/v1/models/refund.ts`)
  - If yes: Assign `@example/sdk-tooling`
- [CHECK] If not, does the filename end with `.py`? (e.g., `sdk/src/payments/v1/models/refund.py`)
  - If yes: Assign `@example/core`
- [DEFAULT] If none of the above: Assign `@example/core`

## Cautions
- The `payments-directory-check` is evaluated first in the hierarchy
- `sdk/tests/` paths take precedence over `sdk/src/payments/` when both are present
- File extensions (e.g., `.ts`, `.py`) do not influence team determination
- Generated directories in `sdk/src/payments/` do not override the `payments` team assignment
- Always verify the path starts with `sdk/src/payments/` before checking other conditions
- The default team (`@example/core`) is only used when no conditions are met