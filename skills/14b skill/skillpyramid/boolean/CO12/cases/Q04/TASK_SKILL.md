# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on directory structure and predefined rules.

## Possible Strategies
Evaluate path components in order of precedence:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. Check if the path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` at any depth (condition c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **generated-model-directory-core-assignment**: Paths containing `generated`, `v2`, or `models` at any depth are assigned to `@example/core` (overrides other conditions).
- **CO-co12-h13**: Presence of `v2` in the path maps to `@example/sdk-tooling` (but this is overridden by the generated-model... rule if both conditions are met).
- **CO-co12-h16**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` (not applicable here).

## Execution Checklist
1. **Parse the path**: Split on `/` and identify directory components.
2. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
3. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/core` (overrides conditions a and b).
5. **Default**: If none of the above apply, assign to `@example/core`.

## Cautions
- Condition evaluation order is critical: `a` > `b` > `c/d/e` > `default`.
- The presence of `v2` or `models` in the path may conflict with other rules, but `generated`, `v2`, or `models` take precedence.
- TypeScript files (`.ts`) are not explicitly handled by the rules but are evaluated based on directory structure.

Current observations and environment feedback always override this skill.