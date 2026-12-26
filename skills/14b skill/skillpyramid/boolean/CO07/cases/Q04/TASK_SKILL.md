# Codeowners Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into repository teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) using structured directory checks.

## Possible Strategies
Evaluate path components in strict order:
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **sdk-path-to-payments-team**: Unconditionally maps `sdk/src/payments/` and `sdk/tests/payments/` paths to `@example/payments`
- **CO-co07-h18**: Notes that generated files might map to `@example/core` but this rule is overridden by condition a
- **CO-co07-h06**: Confirms condition a takes precedence over test path rules

## Execution Checklist
1. Split path on `/` and identify directory components
2. Check if `payments` is the immediate directory after `sdk/src/` or `sdk/tests/`:
   - If true → assign `@example/payments` (condition a)
3. If not, check if path starts with `sdk/tests/`:
   - If true → assign `@example/quality` (condition b)
4. If not, check for `generated`, `v2`, or `models` in any directory depth:
   - If true → assign `@example/sdk-tooling` (conditions c/d/e)
5. If none match → assign `@example/core` (default)

## Cautions
- Condition a (payments module) always overrides generated/v2/models checks
- File extensions (e.g., `.py`) are only considered if all directory conditions fail
- Must strictly follow evaluation order (a > b > c/d/e)

Current observations and environment feedback always override this skill.