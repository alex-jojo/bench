# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating directory structure and filename against predefined conditions.

## Possible Strategies
1. **Check for payments directory**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check for tests directory**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check for special directories**: If any directory is `generated`, `v2`, or `models`, assign to `@example/core`.
4. **Default case**: If none of the above conditions are met, assign to `@example/sdk-tooling`.

## Retrieved Lessons
- **Payments directory priority**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments` (CO-co11-h14).
- **Tests directory mapping**: Paths starting with `sdk/tests/` map to `@example/quality` (CO-co11-h10), but exceptions exist (CO-co11-h13).
- **Special directories**: Presence of `generated`, `v2`, or `models` directories maps to `@example/core` (CO-co11-h17).
- **Default team**: When no conditions match, default to `@example/sdk-tooling` (CO-co11-h19).

## Execution Checklist
- **Check condition a**: Is the path under `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes → `@example/payments`
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes → `@example/quality`
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - If yes → `@example/core`
- **Default**: If none of the above → `@example/sdk-tooling`

## Cautions
- **Condition order matters**: Payments (`a`) and tests (`b`) take precedence over special directories (`c/d/e`).
- **File extensions**: `.py` or `.ts` do not override condition results unless all conditions fail.
- **Ambiguity in tests**: Some paths starting with `sdk/tests/` may map to `@example/core` or `@example/sdk-tooling` (CO-co11-h13).
- **Special directories**: `models` directories often map to `@example/core`, but exceptions exist (CO-co11-h17).

Current observations and environment feedback always override this skill.