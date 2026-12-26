# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership for SDK files based on path structure and CODEOWNERS rules, prioritizing immediate payments directory checks.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` to assign **@example/payments**
2. If not, check for presence of `generated`, `v2`, or `models` directories (at any depth) to assign **@example/sdk-tooling**
3. Default to **@example/core** if no conditions apply

## Retrieved Lessons
- Immediate payments directory after `sdk/src/` or `sdk/tests/` determines **@example/payments** ownership (check-immediate-payments-directory)
- Generated directories in non-payments paths may indicate **@example/sdk-tooling** (CO-co10-h11)

## Execution Checklist
1. Split path on `/` to identify directory components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign **@example/payments** immediately
3. If condition a is false, check for presence of `generated`, `v2`, or `models` in any directory component (conditions c/d/e)
   - If true, assign **@example/sdk-tooling**
4. If none apply, default to **@example/core**

## Cautions
- Generated directories are only evaluated if condition a is false
- File extensions (like `.ts`) are not considered in team assignment
- Paths under `sdk/tests/` with `payments` directory still trigger **@example/payments**

Current observations and environment feedback always override this skill.