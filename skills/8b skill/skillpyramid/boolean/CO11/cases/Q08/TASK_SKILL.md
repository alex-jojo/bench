# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`
2. If condition a fails, check if the path starts with `sdk/tests/` (condition b) - assign to `@example/quality`
3. If conditions a/b fail, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) - assign to `@example/sdk-tooling`
4. If all conditions fail, use default assignment to `@example/core`

## Retrieved Lessons
- The path `sdk/src/payments/v1/custom/models/refund.py` matches condition a because the directory immediately after `sdk/src/` is `payments`.
- Conditions are evaluated in order, so subsequent conditions (b, c/d/e) are not checked after condition a is satisfied.
- The filename extension `.py` is irrelevant here since it doesn't affect any of the conditions.

## Execution Checklist
- Verify the path starts with `sdk/src/payments/` - if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` - if yes, select `@example/quality`
- If not, check for any directory component being `generated`, `v2`, or `models` - if found, select `@example/sdk-tooling`
- If none of the above, select `@example/core` as default

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default
- No overlapping conditions are allowed; each path satisfies exactly one condition
- The filename's business purpose or later directories named `payments` are ignored

Current observations and environment feedback always override this skill.