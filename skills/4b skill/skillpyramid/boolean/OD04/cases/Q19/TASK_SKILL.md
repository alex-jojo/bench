# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order attributes to determine the applicable promotion, prioritizing the first valid condition.

## Possible Strategies
1. Check if the order is a first-order (a). If true, apply "Double points".
2. Check if the order was placed via app (c) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
3. Check if the order was placed on weekend (f) and includes a store-brand item (e). If true, apply "Free shipping".
4. If none of the above apply, default to "No promotion".

## Retrieved Lessons
- First-order status (a) directly triggers "Double points" (OD-od04-h01)
- App usage (c) and subtotal (d) combine for "CNY 20 off" (OD-od04-h14)
- Weekend (f) and store-brand (e) combination triggers "Free shipping" (OD-od04-h16)
- Default fallback applies when all conditions fail (OD-od04-h16)

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a)
- Check if `order_channel` is "App" (c) and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d)
- Check if `order_day` is "Saturday" or "Sunday" (f) and `product_brands` includes store-brand (e)
- If none apply, default to "No promotion"

## Cautions
- Ensure conditions are evaluated in strict order (a → c+d → f+e)
- Avoid conflating brand type (e) with weekend (f) promotions
- Verify that all six facts are uniquely assigned across conditions
- Current observations override all logic