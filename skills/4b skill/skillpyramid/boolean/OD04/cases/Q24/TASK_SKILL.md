# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions related to order attributes.

## Possible Strategies
1. Check if the order is a first-order (a) or if the customer is a member (b) who placed the order through the app (c). If true, apply "Double points".
2. Check if the merchandise subtotal (d) is at least CNY 200 or if the order includes a store-brand item (e). If true, apply "CNY 20 off".
3. Check if the order was placed on Saturday (f). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h01**: First-order status and membership/app combination determine "Double points".
- **OD-od04-h02**: Subtotal or store-brand item determine "CNY 20 off".
- **OD-od04-h20**: Saturday placement determines "Free shipping".

## Execution Checklist
1. **Check first-order status (a)**: If `prior_completed_orders` is 0, apply "Double points".
2. **Check membership/app (b/c)**: If `membership_status` is "Member" and `order_channel` is "App", apply "Double points".
3. **Check subtotal/store-brand (d/e)**: If `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 or `product_brands` is "Store-brand", apply "CNY 20 off".
4. **Check Saturday (f)**: If `order_day` is "Saturday", apply "Free shipping".
5. **Default**: If none of the above, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Do not skip or re-evaluate conditions.
- Ensure that each of the six facts (a, b, c, d, e, f) is used exactly once across the conditions.
- Environment feedback always overrides the skill's recommendations.