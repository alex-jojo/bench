# SDK Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating directory structure and filename patterns against a prioritized set of conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) - assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b) - assign to `@example/quality`
3. If neither a nor b apply, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) - assign to `@example/sdk-tooling`
4. If all else fails, check if the filename ends with `.py` (condition f) - assign to `@example/core`

## Retrieved Lessons
- The path `sdk/src/payments/v2/generated/models/refund.ts` meets condition a (payments directory immediately after sdk/src/) which takes precedence over other conditions.

## Execution Checklist
- Verify the path starts with `sdk/src/payments/` - yes
- Confirm no deeper directory named `payments` exists - not applicable
- Check for test prefix (sdk/tests/) - no
- Look for generated/v2/models directories - present but secondary
- Check filename extension - .ts doesn't trigger condition f

## Cautions
- Conditions are evaluated in strict order: a > b > (c/d/e) > f
- Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories
- `.py` files default to `@example/core` only if no other conditions apply

Current observations and environment feedback always override this skill.