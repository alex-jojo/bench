# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path matches condition a (payments directory immediately after sdk/src or sdk/tests)
2. Check if the path matches condition b (starts with sdk/tests)
3. Check if any directory component matches generated, v2, or models
4. Default to @example/core if none of the above conditions apply

## Retrieved Lessons
- Apply ordered condition evaluation with explicit priority rules (a → b → c/d/e → default)
- Conditions are evaluated in strict order: a → b → c/d/e → default
- No overlapping conditions are allowed; each path satisfies exactly one condition
- Filename extensions (e.g., `.py`, `.ts`) are irrelevant unless part of conditions c/d/e

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order
- Filename extensions only influence the default team
- The first matching condition determines the team ownership

Current observations and environment feedback always override this skill.