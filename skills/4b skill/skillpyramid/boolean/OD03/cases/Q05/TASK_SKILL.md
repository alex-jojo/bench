# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes and condition evaluation.

## Possible Strategies
1. **Check for "Double points"**: If the order is a first order (a), placed via app (c), and includes a store-brand item (e), apply "Double points".
2. **Check for "CNY 20 off"**: If the customer is a member (b) and the order was placed via app (c), apply "CNY 20 off".
3. **Check for "Free shipping"**: If the subtotal is at least CNY 200 (d) and the order includes a store-brand item (e), apply "Free shipping".
4. **Default to "No promotion"**: If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **Double points**: Apply when a customer has a first order, placed via app, and includes a store-brand item (OD-od03-h16).
- **CNY 20 off**: Apply when the customer is a member and the order was placed via app (OD-od03-h12).
- **Free shipping**: Apply when the subtotal is at least CNY 200 and the order includes a store-brand item (OD-od03-h15).

## Execution Checklist
1. **Check condition a (first order)**: If `prior_completed_orders` is 0, proceed to "Double points".
2. **Check condition b (member)**: If `membership_status` is "Member", and `order_channel` is "App", proceed to "CNY 20 off".
3. **Check condition d (subtotal ≥ 200) and e (store-brand item)**: If `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 and `product_brands` includes "store-brand", apply "Free shipping".
4. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order (a → b → d/e).
- Verify that all facts are correctly applied without overlap.
- Current observations and environment feedback always override this skill.