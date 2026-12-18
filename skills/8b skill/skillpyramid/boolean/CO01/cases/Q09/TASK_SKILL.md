# Determine File Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for file paths by evaluating conditions in sequence: payments module first, then tests, then generated/v2/models, with default fallback.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- Payments module paths (condition a) take precedence over all other conditions
- Generated directories (c) override test directories (b)
- Default behavior is `@example/core` unless overridden
- Paths like `sdk/tests/payments/v1/generated/models/test_refund.py` should return `@example/payments`

## Execution Checklist
- Split the path by `/` and identify components
- Check if the second directory after `sdk/` is exactly `payments` (condition a)
- If true, return `@example/payments`
- If false, check if path starts with `sdk/tests/` (condition b)
- If true, return `@example/quality`
- If false, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
- If found, return `@example/sdk-tooling`
- If none match, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions (`.py`) are only considered if all prior conditions fail
- Paths with multiple matching conditions should prioritize payments module (a) over others
- Ensure no other conditions (c/d/e) override payments module detection

Current observations and environment feedback always override this skill.