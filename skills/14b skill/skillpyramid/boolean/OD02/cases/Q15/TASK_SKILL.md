# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating ordered conditions against provided order facts.

## Possible Strategies
Evaluate three ordered conditions in sequence using the six binary facts (a-f). The first true condition determines the promotion; if all are false, apply the default "No promotion". Conditions likely map to:
1. `a AND d` → "CNY 20 off" (first order + subtotal ≥ 200)
2. `e AND d` → "Double points" (store-brand item + subtotal ≥ 200)
3. `c AND f` → "Free shipping" (app + weekend)

## Retrieved Lessons
- From **ordered-condition-promotion-evaluation**: Conditions must be evaluated in a predefined order, with the first true condition determining the promotion.
- From **OD-od02-h14**: When `d` (subtotal ≥ 200) and `e` (store-brand item) are true, "Double points" is applied.
- From **OD-od02-h18**: When `a` (first order) and `d` are true, "CNY 20 off" is applied, overriding other conditions.

## Execution Checklist
1. Check if `a` (prior_completed_orders = 0) and `d` (subtotal ≥ 200) are both true → apply "CNY 20 off".
2. If not, check if `e` (store-brand item) and `d` are both true → apply "Double points".
3. If not, check if `c` (app) and `f` (weekend) are both true → apply "Free shipping".
4. If none apply, default to "No promotion".

## Cautions
- The exact condition order and mappings are inferred from examples and may not be explicitly stated.
- Avoid assuming conditions like `e OR f` or `a AND b` unless explicitly supported by evidence.
- If `a` is false (non-first order), "CNY 20 off" is only applicable if `d` is true and no higher-priority condition is met.

Current observations and environment feedback always override this skill.