# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order is a first-time order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b). If true, apply "Double points".
3. If not, check if the order was placed via the app (c). If true, apply "Double points".
4. If not, check if the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e). If both true, apply "CNY 20 off".
5. If none of the above, apply "No promotion".

## Retrieved Lessons
- "OD-od09-h16": Use d (subtotal ≥200) and e (store-brand item) for "CNY 20 off".
- "OD-od09-h13": Prioritize store-brand item (e) for promotions.
- "double-points-first-order-app": Apply "Double points" for first-time orders via app.

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a).
- Check if `membership_status` is "Member" (b).
- Check if `order_channel` is "App" (c).
- Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d) and `product_brands` includes "store-brand" (e).
- If none of the above, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Higher-priority conditions override lower ones.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Environment feedback always overrides this skill.