# Path-to-Team-Mapping-Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team labels (`@example/payments`, `@example/quality`, `@example/core`, or `@example/sdk-tooling`) based on hierarchical conditions and default fallback.

## Possible Strategies
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.

## Retrieved Lessons
- The rule prioritizes condition a over condition b and condition c/d/e.
- Presence of `generated`, `v2`, or `models` directories overrides condition b but only if condition a is false.
- File extensions (e.g., `.py`) are irrelevant unless explicitly stated in conditions.

## Execution Checklist
1. **Parse the file path** to identify components.
2. **Check condition a**:
   - Split the path on `/`.
   - If the path starts with `sdk/src/` or `sdk/tests/`, check if the next directory is exactly `payments`.
   - If true, assign to `@example/payments`.
3. **If condition a is false**, check condition b:
   - If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **If condition b is false**, check condition c/d/e:
   - Look for any directory component in the path that is `generated`, `v2`, or `models`.
   - If found, assign to `@example/core`.
5. **If none of the above conditions are met**, assign to `@example/sdk-tooling`.

## Cautions
- Strictly follow the evaluation order: a → b → c/d/e → default.
- Avoid assuming that presence of `generated`, `v2`, or `models` in `sdk/tests/` paths automatically assigns to `@example/core` unless condition b is false.
- File extensions (e.g., `.py`) are irrelevant unless explicitly stated in conditions.
- Ensure that the directory check for `payments` is only on the immediate next component after `sdk/src/` or `sdk/tests/`, not later directories.

Current observations and environment feedback always override this skill.