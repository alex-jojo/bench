# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign code ownership teams based on file path structure in a monorepo.

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories at any depth
4. Default to core team if no conditions match

## Retrieved Lessons
- CO-co09-h13 confirms paths starting with `sdk/src/payments` map to `@example/payments` even with `generated`/`models` subdirectories
- CO-co09-h04 establishes that condition a (payments directory) takes precedence over other directory patterns
- CO-co09-h02 shows test files in payments directory map to `@example/core` but this is not applicable here

## Execution Checklist
1. Split path into components: `sdk/src/payments/v2/generated/models/refund.ts`
2. Check condition a: `sdk/src/payments/` matches exactly
3. Since condition a is true, assign to `@example/payments` immediately
4. Do not evaluate conditions b, c, d, e as per evaluation order rules
5. Confirm filename ends with `.ts` (not `.py`), which does not affect this decision

## Cautions
- Must strictly follow evaluation order; later conditions should not override earlier matches
- The presence of `generated`/`models` directories is irrelevant when condition a is satisfied
- Only evaluate deeper directory patterns if condition a is false

Current observations and environment feedback always override this skill.