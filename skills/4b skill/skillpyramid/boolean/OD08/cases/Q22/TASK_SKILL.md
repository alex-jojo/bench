# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order includes a store-brand item and was placed on Saturday. If true, apply "CNY 20 off".
2. If not, check if the order was placed via app and has a subtotal ≥ CNY 200. If true, apply "Free shipping".
3. If not, check if the order is a first order or the customer is a member. If true, apply "Double points".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- "CNY 20 off" applies to Saturday orders (OD-od08-h18).
- "Free shipping" applies to app orders with subtotal ≥ 200 (OD-od08-h03).
- "Double points" applies to first orders or members (OD-od08-h07).

## Execution Checklist
1. Check if `product_brands` includes "store-brand item" and `order_day` is "Saturday":
   - If true, select "CNY 20 off".
2. Else, check if `order_channel` is "App" and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200:
   - If true, select "Free shipping".
3. Else, check if `prior_completed_orders` is 0 or `membership_status` is "Member":
   - If true, select "Double points".
4. Else, select "No promotion".

## Cautions
- Order of condition evaluation is critical. Prioritize conditions with higher priority facts (e.g., Saturday orders).
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- Environment feedback always overrides this skill.