# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in an SDK repository based on directory structure and file type, following CODEOWNERS rules.

## Possible Strategies
1. Check for immediate `payments` directory under `sdk/src/` or `sdk/tests/` (highest priority)
2. If not payments, check for `generated`, `v2`, or `models` directories (any depth)
3. If none match, default to `@example/core` for non-test files or `@example/quality` for test files

## Retrieved Lessons
- Immediate `payments` directory under `sdk/src/` or `sdk/tests/` maps to **@example/payments** (check-immediate-payments-directory)
- Test files in `sdk/tests/` with `generated`, `v2`, or `models` directories map to **@example/sdk-tooling** (CO-co10-h02)
- Test files without specific directory markers map to **@example/quality** (CO-co10-h16)

## Execution Checklist
1. Split path on `/` to identify components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate payments directory)
   - If true, assign **@example/payments**
3. If not, check if path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (any depth)
   - If true, assign **@example/sdk-tooling**
4. If not, check if path starts with `sdk/tests/` (without payments directory)
   - If true, assign **@example/quality**
5. Default to **@example/core** for all other cases

## Cautions
- Never consider filename extensions (e.g., `.ts`, `.py`) for ownership
- Only check for `payments` immediately after `sdk/src/` or `sdk/tests/` (not nested)
- Generated directories (`generated`, `v2`, `models`) only matter if payments condition is false
- Test files in `sdk/tests/` without specific markers default to **@example/quality**

Current observations and environment feedback always override this skill.