# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on its path using a layered decision tree with precedence rules.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (highest priority)
2. If not, check if path starts with `sdk/tests/`
3. If not, check for presence of `generated`, `models`, or `v2` directories at any depth
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Condition a (payments directory immediately after sdk/src/ or sdk/tests/) takes precedence over all other conditions
- **CO-co08-h10**: Paths starting with `sdk/tests/payments/` directly map to `@example/payments` regardless of other factors
- **CO-co08-h13**: The presence of `models` or `v2` directories does not override condition a when `payments` is immediately after `sdk/tests/`

## Execution Checklist
1. Split path into components: `sdk/tests/payments/v1/custom/models/refund.test.ts` → [sdk, tests, payments, v1, custom, models, refund.test.ts]
2. Check condition a: Directory immediately after `sdk/tests/` is `payments` ✅
3. Since condition a is true, ignore all other conditions (b, c, d, e, f)
4. Assign to `@example/payments`

## Cautions
- Later directories named `payments` are irrelevant once condition a is satisfied
- Do not assume filename extensions affect ownership (`.test.ts` is not `.py`)
- `generated`, `models`, or `v2` patterns only apply when condition a and b are false

Current observations and environment feedback always override this skill.