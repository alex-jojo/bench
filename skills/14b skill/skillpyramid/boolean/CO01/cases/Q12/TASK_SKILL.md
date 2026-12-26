# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path based on structured condition evaluation, prioritizing specific patterns like payments modules and test directories.

## Possible Strategies
Evaluate path components in strict order: 
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component containing `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. If not, check if the filename ends with `.py` (condition f)
5. Default to unassigned if no conditions match

## Retrieved Lessons
- From **CO-co01-h14**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` explicitly map to `@example/payments` (condition a takes precedence over other conditions)
- From **CO-co01-h19**: Paths starting with `sdk/tests/` but not under `payments` map to `@example/quality` (condition b)
- From **CO-co01-h02**: When condition a is true but `generated`, `v2`, or `models` directories are present, the team defaults to `@example/core` if filename is not `.py`

## Execution Checklist
1. Split path into components: `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` → `["sdk", "tests", "payments", "v1", "custom", "codecs", "refund_codec.test.ts"]`
2. Check condition a: 
   - Directory immediately after `sdk/tests/` is `payments` → ✅ True
   - Assign `@example/payments` (per CO-co01-h14)
3. Skip conditions b, c/d/e, and f as condition a is satisfied
4. Final team: `@example/payments`

## Cautions
- Strictly follow condition evaluation order (a > b > c/d/e > f)
- Condition a overrides condition b even if the path starts with `sdk/tests/`
- The presence of `v1` does not trigger condition d (`v2`)
- Default team is only used when no conditions match

Current observations and environment feedback always override this skill.