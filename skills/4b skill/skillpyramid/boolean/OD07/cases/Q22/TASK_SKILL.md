# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply the corresponding promotion.
2. Check if the order was placed via app (c) and has subtotal ≥200 (d). If true, apply the corresponding promotion.
3. Check if the order includes a store-brand item (e) and was placed on Saturday (f). If true, apply the corresponding promotion.
4. If none of the above conditions are true, apply "No promotion".

## Retrieved Lessons
- If the order includes a store-brand item and is placed on Saturday, apply "CNY 20 off".
- If the order is placed via app and has subtotal ≥200, apply "CNY 20 off".
- If the order is placed on Saturday, apply "Free shipping".

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a).
- Check if `order_channel` is "App" and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (c and d).
- Check if `product_brands` includes "store-brand" and `order_day` is "Saturday" (e and f).
- If none of the above, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Earlier conditions override later ones.
- Ensure all six facts (a–f) are used exactly once across the three conditions.
- Environment feedback always overrides this skill.