# Promotion Assignment Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first valid promotion based on order conditions evaluated in sequence.

## Possible Strategies
1. Check conditions in order: a → b → c → d → e → f.
2. Apply the promotion associated with the first true condition.
3. If no conditions are true, apply "No promotion".

## Retrieved Lessons
- OD-od02-h11: "Double points" for store-brand and weekend (e and f).
- OD-od02-h10: "CNY 20 off" for subtotal ≥ 200 (d).
- OD-od02-h12: "Free shipping" for app (c) and store-brand (e).

## Execution Checklist
1. Check if a (first order) is true. If yes, apply "Double points".
2. Check if d (subtotal ≥ 200) is true. If yes, apply "CNY 20 off".
3. Check if e (store-brand item) and f (weekend) are true. If yes, apply "Double points".
4. Check if c (app) and e (store-brand) are true. If yes, apply "Free shipping".
5. If none of the above, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure each fact is used exactly once across conditions.
- Environment feedback always overrides this skill.