# Path-to-Team-Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team labels (`@example/payments`, `@example/quality`, `@example/core`, `@example/sdk-tooling`) based on structured conditions about directory structure and depth.

## Possible Strategies
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/core`.
3. **Check condition b**: If the path starts with `sdk/tests/` (but not under `payments`), assign to `@example/quality`.
4. **Default**: Assign to `@example/sdk-tooling` if none of the above apply.

## Retrieved Lessons
- The hierarchical condition evaluation order (a → c/d/e → b → default) ensures correct team assignment.
- `@example/payments` takes precedence over `@example/quality` when paths match both.
- Presence of `generated`, `v2`, or `models` at any depth overrides `@example/quality` but only after checking condition a.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign `@example/payments`.
2. **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes → Assign `@example/core`.
3. **Check condition b**: Does the path start with `sdk/tests/` (but not under `payments`)?
   - If yes → Assign `@example/quality`.
4. **Default**: If none apply → Assign `@example/sdk-tooling`.

## Cautions
- Strictly follow the evaluation order: a → c/d/e → b → default.
- Ignore filename and later `payments` directories after initial match.
- `generated`, `v2`, or `models` at any depth override `@example/quality` but only after condition a is evaluated.
- File extensions (e.g., `.ts`, `.py`) do not affect team assignment unless explicitly stated in conditions.

Current observations and environment feedback always override this skill.