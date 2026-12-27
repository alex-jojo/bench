# Codeowners Directory Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its directory structure according to prioritized conditions.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated` (condition c), `v2` (condition d), or `models` (condition e) directories
4. If none of the above, check if the filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions are met

## Retrieved Lessons
- Prioritize `v2` directories over other conditions (CO-co08-h01)
- Check conditions in strict order (a > b > c > d > e > f) (CO-co08-h18)
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/` (CO-co08-h13)

## Execution Checklist
- Split path into components starting from `sdk/src/` or `sdk/tests/`
- Check if the immediate directory after `sdk/src/` is `payments`
- If yes, return `@example/payments`
- If no, check if path starts with `sdk/tests/` → return `@example/quality`
- If no, check for `generated` → return `@example/sdk-tooling`
- If no, check for `v2` → return `@example/core`
- If no, check for `models` → return `@example/sdk-tooling`
- If no, check if filename ends with `.py` → return `@example/sdk-tooling`
- Default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`
- `v2` directories take precedence over other conditions when present
- Filename checks (f) only apply if no earlier conditions are met
- Current observations and environment feedback always override this skill