# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign code ownership teams based on file path patterns using CODEOWNERS rules.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` at any depth (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- From CO-co06-h16: When a path starts with `sdk/tests/payments/`, the immediate directory after `sdk/tests/` is `payments`, which directly maps to `@example/payments` regardless of deeper subdirectories or file extensions.
- From CO-co06-h17: Paths starting with `sdk/tests/payments/` should be assigned to `@example/payments` even if they contain `generated`, `v2`, or `models` directories.
- From CO-co06-h04: Paths starting with `sdk/tests/` (without `payments` directory) would map to `@example/quality`, but this rule is overridden when condition a is satisfied.

## Execution Checklist
1. Split path into components: `["sdk", "tests", "payments", "v2", "custom", "models", "refund.test.ts"]`
2. Check condition a: Directory immediately after `sdk/tests/` is `payments` ✅
3. Assign `@example/payments` based on condition a
4. Ignore deeper directories (`v2`, `models`) as they do not override condition a
5. Confirm no conflicting conditions (b, c/d/e) apply

## Cautions
- Always evaluate conditions in strict order (a → b → c/d/e → default)
- Do not assume `generated`, `v2`, or `models` directories affect ownership unless condition a is unmet
- Default to `@example/core` only when no conditions a-b are satisfied

Current observations and environment feedback always override this skill.