# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes.

## Possible Strategies
1. Check if the customer is a first-time orderer (a = true). If yes, apply "Double points".
2. If not, check if the customer is a "Member" (b = true) and placed the order through the app (c = true). If both are true, apply "Free shipping".
3. If neither of the above, check if the subtotal is ≥ CNY 200 (d = true), the order includes a store-brand item (e = true), or the order was placed on Saturday/Sunday (f = true). If any of these are true, apply the corresponding promotion.
4. If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od04-h01**: Prioritize first-order status for "Double points".
- **OD-od04-h16**: Use default "No promotion" when all conditions fail.
- **OD-od04-h02**: Apply "CNY 20 off" when subtotal ≥ 200 and no store-brand items.

## Execution Checklist
- **Check first-order status (a)**: If `prior_completed_orders = 0`, apply "Double points".
- **Check membership and app usage (b AND c)**: If `membership_status = "Member"` and `order_channel = "App"`, apply "Free shipping".
- **Check subtotal, store-brand item, or weekend (d OR e OR f)**: 
  - If `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200`, apply "CNY 20 off".
  - If `product_brands = "Store-brand"` and `order_day = "Saturday/Sunday"`, apply "Free shipping".
  - If `order_day = "Saturday/Sunday"`, apply "Free shipping".
- **Default**: If none of the above, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order. 
- Verify that all six facts (a-f) are used exactly once across conditions.
- The default "No promotion" applies only when all conditions are false.
- Use the provided `action_space` to validate label choices.