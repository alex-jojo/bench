# Determine Team Ownership from Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file based on its path structure using a prioritized evaluation of conditions.

## Possible Strategies
1. **Check Condition a**: If the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`), assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (regardless of deeper directories), assign to `@example/quality`.
3. **Check Condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **Condition Priority**: Conditions are evaluated in strict priority order: a → b → c/d/e. This ensures `payments` directories take precedence over test files, and generated/v2/models directories take precedence over default assignments.
- **Filename Relevance**: Only condition b considers the filename suffix (e.g., `.py` files under `sdk/tests/`).

## Execution Checklist
- **Check Condition a**: Split the path into components. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, select `@example/payments`.
- **Check Condition b**: If the path starts with `sdk/tests/`, select `@example/quality` (overrides condition a).
- **Check Condition c/d/e**: Search all directory components for `generated`, `v2`, or `models`. If found, select `@example/sdk-tooling` (overrides conditions a and b).
- **Default**: If no conditions match, select `@example/core`.

## Cautions
- Conditions must be evaluated in strict priority order (a → b → c/d/e).
- The default team (`@example/core`) is only used when no conditions match.
- Filename extensions (e.g., `.py`) are only relevant for condition b.

Current observations and environment feedback always override this skill.