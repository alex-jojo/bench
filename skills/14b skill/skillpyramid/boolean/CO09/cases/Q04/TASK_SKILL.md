# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code-ownership classification based on file path structure and CODEOWNERS policy

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) to determine team ownership, defaulting to core if no conditions match

## Retrieved Lessons
- **CO-co09-h13**: Payment-related paths with `payments` directory immediately after `sdk/src/` map to `@example/payments` regardless of deeper subdirectories
- **CO-co09-h04**: Condition a (payments directory) takes precedence over other flags like `generated`/`models`
- **CO-co09-h02**: Test files in `sdk/tests/payments/` map to `@example/core` but this does not apply to `sdk/src/payments/`

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.ts`
2. Check condition a: Directory immediately after `sdk/src/` is `payments` ✅
3. Check condition b: Path starts with `sdk/tests/` ❌
4. Check condition c/d/e: `generated` directory present but condition a already matches
5. Apply first matching condition: Assign to `@example/payments`

## Cautions
- Generated directories may indicate tooling but are only evaluated after payments condition
- TypeScript files (.ts) are not explicitly handled by conditions but may influence team context
- v1 directory depth does not affect condition evaluation hierarchy

Current observations and environment feedback always override this skill.