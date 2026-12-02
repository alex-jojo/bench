# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on path structure and filename patterns.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path matches condition a (payments directory immediately after sdk/src/ or sdk/tests/)
3. If condition a fails, check condition b (path starts with sdk/tests/)
4. If conditions a/b fail, check for generated/v2/models directories at any depth (condition c/d/e)
5. If none match, default to @example/core

## Retrieved Lessons
- Condition a takes precedence over condition b: paths like `sdk/tests/payments/` map to payments team
- Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions
- The filename suffix (e.g., `.py`) is only relevant for condition b (`.py` files under `sdk/tests/`)

## Execution Checklist
- Split path into components: `sdk`, `tests`, `payments`, `v2`, `generated`, `codecs`, `test_refund_codec.py`
- Check if directory after `sdk/tests/` is exactly `payments` → **Yes** (meets condition a)
- Confirm condition a takes priority over condition b
- No need to evaluate other conditions since condition a is satisfied

## Cautions
- Always evaluate conditions in strict order: a → b → c/d/e
- Generated directories and versioning directories can appear at any depth
- .py files under sdk/tests/ trigger quality team by default unless condition a is met

Current observations and environment feedback always override this skill.