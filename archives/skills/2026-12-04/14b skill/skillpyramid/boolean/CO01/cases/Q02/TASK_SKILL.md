# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership based on file path patterns using a strict hierarchical evaluation order.

## Possible Strategies
Evaluate path components in ordered priority:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories at any depth
4. Default to core if no conditions match

## Retrieved Lessons
- Ordered evaluation of conditions ensures consistent team assignment
- `generated`, `v2`, and `models` directories at any depth trigger `@example/sdk-tooling`
- `sdk/src/payments/` and `sdk/tests/payments/` explicitly map to `@example/payments`

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/generated/models/dispatch.py`
2. Check condition a: `orders` ≠ `payments` → false
3. Check condition b: path starts with `sdk/src/` → false
4. Check condition c/d/e: path contains `generated` and `models` directories → true
5. Assign `@example/sdk-tooling` as first-matching condition

## Cautions
- Strictly follow condition evaluation order (a → b → c/d/e → default)
- Generated/models directories at any depth override test path patterns
- Default team (`@example/core`) only applies when no conditions match

Current observations and environment feedback always override this skill.