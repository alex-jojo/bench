# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to team labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) using prioritized conditions.

## Possible Strategies
Evaluate path components in strict priority order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- From `path-to-team-mapping-logic`: Conditions must be evaluated in strict order (a > b > c/d/e). Later directory components named `payments` should be ignored if condition a is already satisfied.
- From `CO-co02-h03`: Paths starting with `sdk/tests/` and containing `generated` map to `@example/payments` (but this is overridden by condition a when applicable).
- From `CO-co02-h17`: Presence of `v2` and `models` together may map to `@example/core`, but only if condition a is not satisfied.

## Execution Checklist
1. Split the path on `/` and identify the directory components
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - If true, assign `@example/payments` (condition a)
3. If condition a is not met, check if the path starts with `sdk/tests/`:
   - If true, assign `@example/quality` (condition b)
4. If neither a nor b apply, check for presence of any directory component matching `generated`, `v2`, or `models` at any depth:
   - If true, assign `@example/sdk-tooling` (conditions c/d/e)
5. If none of the above conditions apply, assign `@example/core` (default)

## Cautions
- Condition a takes precedence over all other conditions. Do not evaluate lower-priority conditions if condition a is satisfied.
- The presence of `models`, `v2`, or `generated` directories at deeper levels does not override condition a or b.
- File extensions (e.g., `.ts`, `.py`) are only relevant for condition f, which is not prioritized in this evaluation order.
- The default `@example/core` applies only when no other conditions are met.

Current observations and environment feedback always override this skill.