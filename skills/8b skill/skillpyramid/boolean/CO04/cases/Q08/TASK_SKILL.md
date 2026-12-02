# Team Assignment from Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against priority conditions.

## Possible Strategies
1. Check if path starts with `sdk/tests/payments/` or `sdk/src/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for `generated`, `v2`, or `models` directories (condition c/d/e)
4. Default to core team if no conditions match

## Retrieved Lessons
- Use strict priority order for conditions (a > b > c/d/e)
- Focus on directory structure rather than filename extensions
- Handle overlapping conditions through hierarchical evaluation

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` → assign @example/payments
- If not, check if path starts with `sdk/tests/` → assign @example/quality
- If not, check for presence of `generated`, `v2`, or `models` directories → assign @example/sdk-tooling
- If none match, assign @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- Avoid using filename extensions (like .ts) for team assignment
- Ensure directory components are checked at any depth in the path

Current observations and environment feedback always override this skill.