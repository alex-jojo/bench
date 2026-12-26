# Path-to-Team-Mapping-Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate conditions in strict order: check for `payments` module first, then `tests` prefix, then presence of `generated`, `v2`, or `models` directories. Use the first matching condition to assign the team label.

## Retrieved Lessons
The "path-to-team-mapping-rules" skill provides a hierarchical condition evaluation pattern, emphasizing strict order enforcement and ensuring that filename extensions (like `.test.ts`) are not misinterpreted as `.py` files.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` and condition a is false, assign to `@example/quality`.
3. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models` and conditions a and b are false, assign to `@example/core`.
4. **Default**: If none of the above apply, assign to `@example/sdk-tooling`.

## Cautions
- Ensure condition evaluation order is strictly enforced (a → b → c/d/e).
- Avoid assuming `@example/core` applies to `sdk/tests/` paths unless `generated`, `v2`, or `models` are explicitly present.
- File extensions (e.g., `.test.ts`) do not affect team assignment unless explicitly stated in conditions.

Current observations and environment feedback always override this skill.