# Promotion Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
Evaluate conditions a (first order), c (app), and d (subtotal ≥ CNY 200) in order. If any condition is true, apply the corresponding promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- Use condition-evaluation-sequence to check a, c, d in order
- Apply "Double points" when c (app) and e (store-brand) are true (from od-od09-h06)
- Apply "CNY 20 off" when c (app) and d (subtotal ≥200) are true (from od-od09-h08)
- Default to "No promotion" if all conditions are false

## Execution Checklist
1. Check if the order is a first order (a): `prior_completed_orders == 0`
2. Check if the order was placed via app (c): `order_channel == "App"`
3. Check if the subtotal is ≥ CNY 200 (d): `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200`
4. If any condition is true, apply the corresponding promotion:
   - a → "Double points" (if a is true)
   - c and e → "Double points" (if c and e are true)
   - c and d → "CNY 20 off" (if c and d are true)
   - d → "Free shipping" (if d is true)
5. If all conditions are false, apply "No promotion"

## Cautions
- Conditions must be evaluated in the exact order: a → c → d
- "Double points" takes precedence if both c and e are true
- "CNY 20 off" applies when c and d are true
- "Free shipping" is only applicable if d is true and no earlier conditions override
- Default to "No promotion" only if all conditions are false