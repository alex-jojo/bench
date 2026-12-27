# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's attributes and the store's conditions.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b). If true, apply "Double points".
3. If not, check if the order was placed via the app (c). If true, apply "Free shipping".
4. If not, check if the subtotal is ≥ 200 (d) or includes a store-brand item (e). If true, apply "CNY 20 off".
5. If not, check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
6. If none apply, default to "No promotion".

## Retrieved Lessons
- First order (a) → "Double points" (OD-od03-h14).
- Store-brand item (e) + subtotal ≥ 200 (d) → "Free shipping" (OD-od03-h15).
- Saturday/Sunday (f) → "Free shipping" (OD-od03-h11).

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a).
- If false, check if `membership_status` is "Member" (b).
- If false, check if `order_channel` is "App" (c).
- If false, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d) or `product_brands` includes "Includes a store-brand item" (e).
- If false, check if `order_day` is Saturday/Sunday (f).
- If all false, apply "No promotion".

## Cautions
- Ensure the order's attributes are evaluated in the correct sequence.
- Prioritize conditions based on the problem's specified order.
- Current observations and environment feedback always override this skill.