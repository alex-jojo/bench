# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order is a first order (a = true). If yes, apply "CNY 20 off".
2. If not, check if the subtotal is ≥ CNY 200 (d = true). If yes, apply "Free shipping".
3. If not, check if the order was placed on Saturday/Sunday (f = true). If yes, apply "Double points".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- First-order (a) → "CNY 20 off" (OD-od07-h09)
- Subtotal ≥ 200 (d) → "Free shipping" (OD-od07-h02)
- Weekend (f) → "Double points" (OD-od07-h14)

## Execution Checklist
- Check if `prior_completed_orders == 0` (a = true)
- If false, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` (d = true)
- If false, check if `order_day` is "Saturday" or "Sunday" (f = true)
- If none are true, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order (a → d → f).
- Verify that all facts are correctly mapped to their respective conditions.
- Current observations and environment feedback always override this skill.