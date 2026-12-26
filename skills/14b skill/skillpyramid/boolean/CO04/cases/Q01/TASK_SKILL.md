# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code ownership assignment based on file path patterns in a repository

## Possible Strategies
Evaluate path components against ordered conditions (a > b > c/d/e) to determine team ownership using CODEOWNERS policy rules:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. If not, check if path starts with `sdk/tests/`
3. If not, check for presence of `generated`, `v2`, or `models` directories
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **CO-co04-h10**: File paths with `payments` directly under `sdk/src/` or `sdk/tests/` map to `@example/payments` regardless of deeper directories like `v1`, `generated`, or `models`
- **CO-co04-h03**: Paths starting with `sdk/tests/` map to `@example/quality` but only if condition a is not met
- **CO-co04-h19**: Paths starting with `sdk/tests/` and ending with `.py` map to `@example/sdk-tooling`, but this does not apply to `.ts` files

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/models/refund.ts` → `["sdk", "src", "payments", "v1", "generated", "models", "refund.ts"]`
2. Check condition a: Directory immediately after `sdk/src/` is `payments` ✅
3. Since condition a is true, skip conditions b, c, d, e
4. Assign to `@example/payments` based on rule a

## Cautions
- Do not assume team ownership based on filename alone (`.ts` here is irrelevant)
- Avoid conflating directory depth with ownership rules (`v1`, `generated`, `models` are ignored when condition a is true)
- Verify condition order strictly as defined (a > b > c/d/e)

Current observations and environment feedback always override this skill.