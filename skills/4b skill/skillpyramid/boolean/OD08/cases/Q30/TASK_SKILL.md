# Promotion Selector for Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion based on order attributes using sequential condition evaluation.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. Check if the customer is a member (b). If true, apply "Double points".
3. Check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
4. Check if the subtotal is ≥ CNY 200 (d). If true, apply "Free shipping".
5. Check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
6. Default to "No promotion".

## Retrieved Lessons
- **OD-od08-h07**: Apply "Free shipping" when order is placed on Saturday/Sunday.
- **OD-od08-h14**: Apply "Free shipping" when subtotal ≥ CNY 200.
- **Condition-Order-Driven Promotion Assignment**: Sequential evaluation of conditions.

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a): false
- Check if `membership_status` is "Member" (b): true → apply "Double points"
- Check if `order_day` is Saturday/Sunday (f): true → but since b is already true, skip
- Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d): false
- Check if `product_brands` includes store-brand item (e): true → but since b is already true, skip
- Default: "No promotion"

## Cautions
- Conditions must be evaluated in strict order. If a higher-priority condition is true, lower ones are skipped.
- Environment feedback always overrides this skill.
- Ensure all six facts (a-f) are used exactly once across conditions.