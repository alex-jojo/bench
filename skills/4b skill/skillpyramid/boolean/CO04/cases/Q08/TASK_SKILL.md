# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on repository-specific CODEOWNERS rules, prioritizing directory structure over filename patterns.

## Possible Strategies
1. Split the file path into components starting from `sdk/tests/`
2. Check if the immediate next directory is `payments` (condition a)
3. If not, check if the path starts with `sdk/tests/` (condition b)
4. If not, check for `generated` (c), `v2` (d), or `models` (e) directories at any depth
5. Use the default team if none of the conditions apply

## Retrieved Lessons
- Paths starting with `sdk/tests/payments/` always map to `@example/payments` (CO-co04-h09)
- `payments` directory takes precedence over `v2`, `generated`, or `models` (CO-co04-h16)
- Filename extensions like `.test.ts` do not override directory structure (CO-co04-h05)
- Incorrect submissions like `@example/quality` are ruled out when `payments` is present (CO-co04-h14)

## Execution Checklist
1. Split path into components: `sdk/tests/payments/v2/generated/models/refund.test.ts`
2. Check if directory after `sdk/tests/` is `payments` → YES
3. Confirm no conflicting conditions (v2, generated, models) override condition a
4. Use `@example/payments` as the owning team

## Cautions
- Always prioritize condition a over other conditions
- Verify directory depth for `generated/models` patterns
- Filename extensions (e.g., `.test.ts`) do not override directory structure
- Current observations and environment feedback always override this skill