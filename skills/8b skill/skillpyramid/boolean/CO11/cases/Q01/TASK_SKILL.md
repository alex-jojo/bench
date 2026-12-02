# File Team Identifier Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components and filename extensions according to priority rules.

## Possible Strategies
1. Check for presence of `generated`, `v2`, or `models` directories at any depth (highest priority)
2. Check if path starts with `sdk/tests/` (second priority)
3. Check if payments directory follows `sdk/src/` or `sdk/tests/` (third priority)
4. Default to `.py` files as core team if no other conditions match

## Retrieved Lessons
- **Generated/v2/models directories** override other conditions (CO-co11-h18)
- **Payments directory** under `sdk/tests/` maps to `@example/payments` (CO-co11-h08)
- **Test files** in `sdk/tests/` may map to `@example/sdk-tooling` or `@example/core` (CO-co11-h13)
- **Models directory** directly maps to `@example/core` (CO-co11-h07)

## Execution Checklist
1. Split the path into components and identify all directory names
2. Check if any directory is exactly `generated`, `v2`, or `models` (conditions c/d/e)
   - If yes → assign `@example/sdk-tooling`
3. If not, check if path starts with `sdk/tests/` (condition b)
   - If yes → assign `@example/quality`
4. If not, check if payments directory follows `sdk/src/` or `sdk/tests/` (condition a)
   - If yes → assign `@example/payments`
5. If none match, check if filename ends with `.py` (condition f)
   - If yes → assign `@example/core`

## Cautions
- Prioritize directory checks over filename extensions
- `generated`, `v2`, and `models` directories take precedence over tests/payments
- `.py` files default to core team when no other conditions match
- Test files in `sdk/tests/` may require additional validation for team ownership

Current observations and environment feedback always override this skill.