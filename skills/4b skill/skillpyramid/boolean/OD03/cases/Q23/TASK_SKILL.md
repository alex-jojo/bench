# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order is a first order (a) and includes a store-brand item (e) → "Double points"
2. Check if the order was placed on Saturday/Sunday (f) and has a subtotal ≥ CNY 200 (d) → "Free shipping"
3. Check if the customer is a member (b) and placed via app (c) → "CNY 20 off"
4. Default to "No promotion" if none apply

## Retrieved Lessons
- Condition-based promotion hierarchy: Evaluate conditions in order, applying first valid rule
- Double points promotion: Requires first order and store-brand item
- CNY 20 off promotion: Requires membership and app usage

## Execution Checklist
1. Check if `prior_completed_orders` is 0 and `product_brands` includes store-brand item
2. Check if `order_day` is Saturday/Sunday and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200
3. Check if `membership_status` is Member and `order_channel` is app
4. If none apply, select "No promotion"

## Cautions
- Ensure all six facts are used exactly once across conditions
- Prioritize condition order as specified in the task structure
- Environment feedback always overrides this skill