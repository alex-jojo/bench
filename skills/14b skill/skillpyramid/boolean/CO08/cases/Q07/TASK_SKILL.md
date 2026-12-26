# Path-to-Team-Mapping-Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team labels (`@example/payments`, `@example/quality`, `@example/core`, or `@example/sdk-tooling`) based on directory structure and filename patterns.

## Possible Strategies
Evaluate path components in strict order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).
4. Default to `@example/sdk-tooling` if none apply.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Prioritize condition a for `payments` directories under `sdk/src/` or `sdk/tests/`. If true, assign `@example/payments` immediately without evaluating other conditions. For `sdk/tests/` paths not matching condition a, assign `@example/quality`. For paths containing `generated`, `v2`, or `models` at any depth, assign `@example/core`. Use `@example/sdk-tooling` as a fallback.

## Execution Checklist
1. **Check condition a**: Split the path on `/`. If the component after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` and condition a is false, assign `@example/quality`.
3. **Check conditions c/d/e**: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/core`.
4. **Default**: If none of the above apply, assign `@example/sdk-tooling`.

## Cautions
- Strictly follow the evaluation order: condition a > condition b > conditions c/d/e > default.
- Do not consider filename content (e.g., `refund_codec.py`) for condition a.
- `v1` in the path does not trigger conditions c/d/e since it is not `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.