# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against CODEOWNERS rules to assign ownership teams for repository files

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c, d, e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h16**: Files starting with `sdk/src/payments/` or `sdk/tests/payments/` directly map to `@example/payments`, regardless of deeper subdirectories or file extensions
- **CO-co06-h13**: Confirmed that `sdk/src/payments/v1/custom/models/refund.ts` correctly maps to `@example/payments` even with `models` directory present
- **CO-co06-h01**: `v2` directories do not override `payments` directory ownership when condition a is satisfied

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/custom/models/refund.py` → `["sdk", "src", "payments", "v1", "custom", "models", "refund.py"]`
2. Check condition a: Directory immediately after `sdk/src/` is `payments` ✅
3. Since condition a is true, ignore deeper directories (`v1`, `custom`, `models`) and file extension `.py`
4. Assign `@example/payments` as the team

## Cautions
- Must evaluate conditions in strict order (a → b → c)
- `generated`, `v2`, and `models` directories only matter when condition a is false
- Do not assume `models` directories map to `@example/sdk-tooling` unless condition a is false
- Default to `@example/core` only when no conditions a, b, or c are met

Current observations and environment feedback always override this skill.