# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in a monorepo based on structured condition hierarchy, prioritizing specific directory patterns and file types.

## Possible Strategies
Evaluate file paths using the defined condition hierarchy:
1. Check for payments module priority (condition a)
2. Evaluate test-specific directories (condition b)
3. Check for generated/models + .py (conditions c/d/e + f)
4. Use default fallback

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Core logic for evaluating path components against ordered conditions (a > b > c/d/e).
- **CO-co07-h12**: Highlights that `sdk/tests/` paths with `.py` files map to `@example/core`.
- **CO-co07-h18**: Confirms `generated` + `.py` files map to `@example/core` when condition a is not met.
- **CO-co07-h04**: Shows `models` + `.py` can override condition a in some cases, but this is not applicable here.
- **CO-co07-h17**: Emphasizes condition a takes precedence over other conditions when path starts with `sdk/src/payments/` or `sdk/tests/payments/`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - For this file: `sdk/src/payments/v1/generated/codecs/refund_codec.py` → **Yes** (starts with `sdk/src/payments/`)
   - Assign to `@example/payments` unless overridden by later conditions (which cannot happen per rules)

2. **If condition a is false**, check condition b: Does the path start with `sdk/tests/`?
   - Not applicable here (condition a is true)

3. **If condition a and b are false**, check for presence of `generated`, `v2`, or `models` (conditions c/d/e) **and** `.py` (condition f)?
   - Not applicable here (condition a is true)

4. **Default fallback**: Assign to `@example/quality` or `@example/core` if none apply.
   - Not applicable here (condition a is true)

## Cautions
- Must strictly follow condition evaluation order (a > b > c/d/e)
- Must not consider later directory components named 'payments' after initial condition a check
- Must correctly interpret the presence of 'generated' at any depth (but it does not override condition a when true)
- Do not assume `.py` files in `sdk/src/` paths automatically map to `@example/core` unless condition a is false

Current observations and environment feedback always override this skill.