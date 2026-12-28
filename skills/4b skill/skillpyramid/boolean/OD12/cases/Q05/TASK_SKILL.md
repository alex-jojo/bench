# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's attributes and conditions.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply the promotion for first-order status.
2. Check if the customer is a member (b). If true, apply the promotion for membership status.
3. Check if the order was placed via app (c) and has a subtotal ≥ CNY 200 (d). If true, apply the "CNY 20 off" promotion.
4. Check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f). If true, apply the "Free shipping" promotion.
5. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od12-h18**: App orders with a subtotal ≥ CNY 200 trigger "CNY 20 off".
- **OD-od12-h03**: Membership status (b) triggers "Double points".
- **OD-od12-h05**: App orders with store-brand items and weekend placement may trigger "Double points" or "Free shipping".
- **OD-od12-h14**: First-order status (a) with membership (b) triggers "Double points".
- **OD-od12-h20**: App orders (c) trigger "Free shipping" when other conditions are not met.

## Execution Checklist
1. **Check first-order status (a)**: If `prior_completed_orders` is 0, apply "Double points".
2. **Check membership status (b)**: If `membership_status` is "Member", apply "Double points".
3. **Check app and subtotal (c and d)**: If `order_channel` is "App" and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200, apply "CNY 20 off".
4. **Check store-brand and weekend (e and f)**: If `product_brands` includes "store-brand" and `order_day` is "Saturday/Sunday", apply "Free shipping".
5. **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order to avoid overwriting earlier conditions.
- Confirm all facts are applied exactly once across the conditions.
- Environment feedback always overrides the generated skill.