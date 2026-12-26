# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve code ownership for files in a monorepo by evaluating path components against a strict priority hierarchy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check for `generated`, `v2`, or `models` directories at any depth
3. Default to `@example/quality` if no rules apply

## Retrieved Lessons
- CO-co11-h04: Paths starting with `sdk/src/payments` or `sdk/tests/payments` are directly assigned to `@example/payments` without further checks
- CO-co11-h19: Non-payments paths in `sdk/src/` fall back to `@example/quality` unless other conditions apply
- priority-based-path-to-team-mapping: Conditions must be evaluated in strict order (a > b > c/d/e > f)

## Execution Checklist
1. Split path on `/` and identify the directory immediately after `sdk/src/` or `sdk/tests/`
2. If this directory is exactly `payments` (condition a), assign to `@example/payments` and stop evaluation
3. If path starts with `sdk/tests/` (condition b), check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) AND filename ends with `.py` (condition f)
4. If conditions c/d/e are met without condition b, assign to `@example/core`
5. Default to `@example/quality` if no conditions apply

## Cautions
- Condition a overrides all other conditions
- File extensions only matter for condition b evaluation
- `generated`, `v2`, and `models` directories at any depth trigger lower-priority rules
- Never assume `@example/core` applies to paths outside `sdk/`

Current observations and environment feedback always override this skill.