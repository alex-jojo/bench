# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and prioritized conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) → assign to `@example/quality`
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → assign to `@example/payments`
3. If not, check for `generated`, `v2`, or `models` in any directory component (conditions c/d/e) → assign to `@example/sdk-tooling`
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- Prioritize `sdk/tests/` paths for `@example/quality` (CO-co05-h04)
- `v2` directories do not override `sdk/tests/` condition (CO-co05-h06)
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/` (payments-team-determination)

## Execution Checklist
- Check if path starts with `sdk/tests/` → if yes, assign to `@example/quality`
- If not, check if directory after `sdk/src/` or `sdk/tests/` is `payments` → if yes, assign to `@example/payments`
- If not, check for `generated`, `v2`, or `models` in any directory → assign to `@example/sdk-tooling`
- If none apply, assign to `@example/core`

## Cautions
- Conditions are evaluated in strict order: a → b → c/d/e → default
- `v2` directories do not override `sdk/tests/` condition
- File extensions (e.g., `.py`) are not considered in team assignment
- Always verify against the repository's CODEOWNERS policy

Current observations and environment feedback always override this skill.