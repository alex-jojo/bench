# Determine Team Ownership from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into code ownership teams using predefined conditions and ordered priority rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing conditions in sequence. Condition a (payments module check) takes precedence over all others.

## Retrieved Lessons
- CO-co04-h10: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` regardless of deeper directories like `v1`, `generated`, or `models`.
- CO-co04-h11: Confirms that `sdk/src/payments/...` paths always map to `@example/payments` even with `v1` or `custom` subdirectories.
- CO-co04-h13: Reinforces that condition a (payments directory immediately after `sdk/src/` or `sdk/tests/`) is the highest priority for assigning `@example/payments`.

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.ts`
2. Check if condition a is met: 
   - Directory immediately after `sdk/src/` is `payments` ✅
3. If condition a is true, assign `@example/payments` directly
4. If condition a were false, check:
   - Does path start with `sdk/tests/`? ❌
   - Are there any `generated`, `v2`, or `models` directories at any depth? ✅ (but condition a takes precedence)
5. Default to `@example/core` only if no conditions apply

## Cautions
- Condition a (payments module check) always overrides other conditions
- Generated directories at any depth are irrelevant if condition a is true
- Default to core only when no other conditions are met
- `.ts` file extensions do not trigger any special conditions in this case

Current observations and environment feedback always override this skill.