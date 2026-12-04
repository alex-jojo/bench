# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
1. Check for payments module priority (condition a) first
2. If not payments, evaluate test-specific directories (condition b)
3. Check for generated/models + .py (conditions c/d/e + f)
4. Default to core or quality if none apply

## Retrieved Lessons
- From "hierarchical-path-team-assignment": Condition a (payments module) takes precedence over all other conditions
- From "CO-co07-h17": Paths starting with `sdk/tests/payments/` always map to `@example/payments` regardless of other components
- From "CO-co07-h12": Files in `sdk/tests/` with `.py` extensions map to `@example/core` when condition a is not met
- From "CO-co07-h18": Generated directories with `.py` files map to `@example/core` when condition a is not met

## Execution Checklist
1. Split path into components: `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → [sdk, tests, payments, v2, generated, codecs, test_refund_codec.py]
2. Check condition a: Path starts with `sdk/tests/payments/` → ✅ True
3. Since condition a is true, no further checks needed
4. Assign to `@example/payments` based on condition a

## Cautions
- Always prioritize condition a when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- Do not consider filename extensions or nested directories when condition a is satisfied
- The presence of `generated`, `v2`, or `models` directories is irrelevant when condition a applies
- Only use other conditions (b, c/d/e, f) when condition a is false

Current observations and environment feedback always override this skill.