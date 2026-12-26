# Determine SDK Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership for SDK files based on path patterns and CODEOWNERS rules, prioritizing immediate payments directory checks.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate payments directory)
2. If not, check if the path starts with `sdk/tests/` and contains `models`, `v2`, or `generated` directories
3. Default to @example/core if no conditions match

## Retrieved Lessons
- Immediate payments directory in `sdk/src/` or `sdk/tests/` paths determines @example/payments ownership (check-immediate-payments-directory)
- Test paths containing `models` directories may indicate @example/quality ownership (CO-co10-h05)
- Payments directory takes precedence over other conditions in test paths (CO-co10-h16)

## Execution Checklist
1. Split the file path on `/` to identify directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`:
   - If true, assign **@example/payments**
3. If not, check if the path starts with `sdk/tests/`:
   - If true, check for presence of `models`, `v2`, or `generated` directories at any depth
   - If found, assign **@example/quality**
4. If none of the above conditions apply:
   - Default to **@example/core**

## Cautions
- Always evaluate conditions in strict order (payments check first)
- File extensions (like `.py`) do not influence team assignment
- Generated directories (`generated`, `models`, `v2`) at any depth trigger different rules only if payments condition is not met

Current observations and environment feedback always override this skill.