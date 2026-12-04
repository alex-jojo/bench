# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into one of four team ownership labels (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) using ordered condition evaluation.

## Possible Strategies
1. Check for immediate `payments` directory after `sdk/src/` or `sdk/tests/` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co03-h08**: Paths with `payments` directory immediately after `sdk/src/` or `sdk/tests/` map to `@example/payments`
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth map to `@example/sdk-tooling` and override earlier conditions
- **ordered-path-evaluation**: Conditions are evaluated in strict sequence (a → b → c → d → e → f), with first match determining ownership

## Execution Checklist
1. Split path into components: `sdk/src/orders/v1/generated/models/dispatch.py` → [`sdk`, `src`, `orders`, `v1`, `generated`, `models`, `dispatch.py`]
2. Check condition a: Does directory immediately after `sdk/src/` equal `payments`? `orders` ≠ `payments` → ❌
3. Check condition b: Does path start with `sdk/tests/`? Starts with `sdk/src/` → ❌
4. Check condition c: Does any directory component equal `generated`? Yes (`generated`) → ✅
5. Apply override rule: Paths with `generated` at any depth map to `@example/sdk-tooling` (from CO-co03-h05)

## Cautions
- `generated`, `v2`, or `models` directories at any depth override earlier conditions
- Condition a takes precedence when applicable (but not in this case)
- File extension `.py` (condition f) is only evaluated if all prior conditions fail

Current observations and environment feedback always override this skill.