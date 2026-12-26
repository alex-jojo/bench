# Path-to-Team-Mapping-Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate the file path against the following ordered conditions:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check for any occurrence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e).
4. If none apply, default to `@example/sdk-tooling`.

## Retrieved Lessons
- The hierarchical condition evaluation pattern ensures `@example/payments` takes precedence over `@example/quality`, which in turn takes precedence over `@example/core`.
- The presence of `generated`, `v2`, or `models` directories overrides the `tests` prefix condition.
- File extensions like `.ts` do not trigger condition f (`.py` check) and are ignored unless explicitly stated in conditions.

## Execution Checklist
1. **Check condition a**: Split the path on `/` and verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` and condition a is false, assign `@example/quality`.
3. **Check conditions c/d/e**: Scan all directory components for `generated`, `v2`, or `models` at any depth. If found, assign `@example/core`.
4. **Default**: If none of the above conditions are met, assign `@example/sdk-tooling`.

## Cautions
- Strictly follow the evaluation order: a → b → c/d/e → default.
- The presence of `v1` in the path does not satisfy condition d (`v2`).
- TypeScript files (`.ts`) do not trigger condition f (`.py` check) and are treated as any other file type.
- Avoid assuming `@example/core` applies to paths with `tests` unless `generated`, `v2`, or `models` are explicitly present.

Current observations and environment feedback always override this skill.