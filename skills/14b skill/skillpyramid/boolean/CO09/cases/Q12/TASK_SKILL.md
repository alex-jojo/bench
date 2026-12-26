# Codeowners Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into one of four teams based on path structure and CODEOWNERS policy

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) using directory structure and filename patterns to determine team ownership. Prioritize conditions in sequence and apply first matching rule.

## Retrieved Lessons
- CO-co09-h06: Files containing `generated` directories map to `@example/sdk-tooling`
- CO-co09-h02: Test files in `sdk/tests/payments/` map to `@example/core`
- CO-co09-h09: Default to `@example/core` when none of a, b, or c/d/e conditions apply

## Execution Checklist
1. Split path into components: `["sdk", "src", "orders", "v1", "custom", "codecs", "dispatch_codec.ts"]`
2. Check condition a: Does directory immediately after `sdk/src/` equal `payments`? ❌ `orders` ≠ `payments`
3. Check condition b: Does path start with `sdk/tests/`? ❌ Starts with `sdk/src/`
4. Check conditions c/d/e: Does any directory component equal `generated`, `v2`, or `models`? ❌ None found
5. Apply default rule from CO-co09-h09: When a, b, and c/d/e all fail, assign to `@example/core`

## Cautions
- Default assignment requires explicit policy definition (CO-co09-h09)
- File extensions (.ts) may influence team assignment indirectly
- Path components like "custom" may require additional context

Current observations and environment feedback always override this skill.