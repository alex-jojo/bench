# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership label to a file path based on CODEOWNERS policy rules

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) to select the first matching team, defaulting to core if no conditions match

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (takes precedence over all other conditions)
- **CO-co04-h11**: Confirms condition a (payments directory) overrides deeper directories like `v1`, `generated`, or `models`
- **CO-co04-h19**: Establishes that `sdk/tests/` paths map to `@example/sdk-tooling` when not under payments

## Execution Checklist
1. Split path into components: `["sdk", "src", "payments", "v1", "generated", "models", "refund.ts"]`
2. Check condition a: Path starts with `sdk/src/payments/` ✅
3. Assign `@example/payments` immediately (condition a takes precedence)
4. Ignore deeper components (`v1`, `generated`, `models`) and file extension `.ts`
5. No need to evaluate conditions b, c, d, e

## Cautions
- Strictly follow evaluation order: a → b → c/d/e → default
- Default to `@example/core` only when all conditions fail
- File extension (.ts) is irrelevant if condition a is satisfied

Current observations and environment feedback always override this skill.