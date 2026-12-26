# File Ownership Classification Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against prioritized conditions to select the correct team from allowed options.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b) - this directly maps to `@example/quality` as confirmed by multiple observations (CO-co07-h02, CO-co07-h06, CO-co07-h14).
2. If condition b is true, prioritize it over other conditions (including `v2` directories).
3. For paths under `sdk/tests/payments/` (condition a), use `@example/payments` but this does not apply here.
4. If no conditions match, use the default `@example/core`.

## Retrieved Lessons
- Paths starting with `sdk/tests/` (condition b) consistently map to `@example/quality` across multiple observations.
- The presence of `v2` directories (condition d) does not override condition b when both are present.
- Paths under `sdk/tests/payments/` (condition a) map to `@example/payments` but this is not applicable to the current path.
- `generated` directories (condition c) and other components do not override condition b in this context.

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b). If true, select `@example/quality`.
- If condition b is false, check for `v2` directory (condition d). If true, consider `@example/quality` but only if no higher priority conditions apply.
- If neither b nor d apply, check for `payments` directory (condition a) which would map to `@example/payments`.
- If none of the conditions apply, use the default `@example/core`.

Cautions
- Condition b takes priority over all other conditions including `v2` directories.
- The presence of `generated` or `models` directories does not override condition b.
- Paths under `sdk/tests/payments/` are an exception but do not apply to this specific path.
- Always verify against the current observation as environment feedback may reveal new patterns.