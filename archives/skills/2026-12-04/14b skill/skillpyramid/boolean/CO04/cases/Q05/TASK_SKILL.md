# Codeowners Path Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files based on CODEOWNERS path rules by evaluating ordered conditions

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth AND `.py` extension (conditions c/d/e + f)

## Retrieved Lessons
- **payments-path-rule**: Assigns `@example/payments` for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- **CO-co04-h19**: Confirms `sdk/tests/` paths map to `@example/sdk-tooling` unless overridden by deeper conditions
- **CO-co04-h17**: Establishes rule that `(generated OR v2 OR models) AND .py` → `@example/sdk-tooling`
- **CO-co04-h12**: Reinforces that `generated` directories at any depth assign to `@example/sdk-tooling`

## Execution Checklist
1. Split path into components: `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`
2. Check condition a: Does path start with `sdk/src/payments/` or `sdk/tests/payments/`? ❌ No (starts with `orders`)
3. Check condition b: Does path start with `sdk/tests/`? ✅ Yes
4. Check condition c/d/e: Are there `generated`, `v2`, or `models` directories at any depth? ✅ `v2` and `generated` present
5. Check condition f: Does filename end with `.py`? ✅ Yes
6. Apply rule: `(c OR d OR e) AND f` → `@example/sdk-tooling`

## Cautions
- Condition evaluation order is critical (a → b → c/d/e/f)
- `generated` directories override `sdk/tests/` paths
- Default to `@example/core` only when no conditions match
- `.py` extension is required for c/d/e conditions to trigger

Current observations and environment feedback always override this skill.