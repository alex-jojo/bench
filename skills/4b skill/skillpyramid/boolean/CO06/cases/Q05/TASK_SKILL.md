# determine-team-by-path-conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label based on directory structure and filename rules for file paths starting with `sdk/tests/`.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, apply directory and filename rules to determine the team.
2. If condition b is true, evaluate directory components for `v2`, `models`, or `generated` at any depth. However, condition b takes precedence over other conditions.
3. If no other conditions apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h11**: Paths in `sdk/tests/` are assigned to `@example/quality` unless overridden by `payments` directories.
- **CO-co06-h15**: Paths in `sdk/tests/` use prioritized rules, with `v2` directories mapping to `@example/core` but only if condition b is not met.
- **CO-co06-h12**: Directory structure rules (e.g., `v2`, `models`, `generated`) are evaluated in order, but condition b overrides them.

## Execution Checklist
- **Check if path starts with `sdk/tests/`**: Yes (current path: `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`).
- **Apply condition b**: True → Team is `@example/quality`.
- **Verify no overriding conditions**: No other conditions (a, c, d, e, f) apply because condition b is true and takes precedence.
- **Final team assignment**: `@example/quality`.

## Cautions
- Ensure the path starts with `sdk/tests/` before applying other conditions.
- Do not check `v2`, `models`, or `generated` directories if condition b is already true.
- The filename suffix (`.test.ts`) does not override condition b.