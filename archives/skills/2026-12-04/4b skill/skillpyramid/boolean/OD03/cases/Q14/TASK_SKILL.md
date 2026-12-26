# Promotion Determination Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order is a first order (a) and includes a store-brand item (e) with app usage (c) → Double points
2. Check if the customer is a member (b) and ordered via app (c) → CNY 20 off
3. Check if the order includes a store-brand item (e) and meets the subtotal threshold (d) → Free shipping
4. Default to "No promotion" if none of the above conditions are met

## Retrieved Lessons
- Double points apply when a (first order), c (app), and e (store-brand) are true
- CNY 20 off applies when b (member) and c (app) are true
- Free shipping applies when e (store-brand) and d (subtotal ≥ 200) are true

## Execution Checklist
1. Check if a is true (prior_completed_orders = 0)
2. Check if b is true (membership_status = "Member")
3. Check if c is true (order_channel = "App")
4. Check if d is true (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
5. Check if e is true (product_brands includes "store-brand")
6. Check if f is true (order_day is Saturday/Sunday)
7. Apply the first true condition from the ordered checks
8. Default to "No promotion" if all conditions are false

## Cautions
- Strictly follow the condition evaluation order
- Ensure each of the six facts (a-f) is used exactly once across the three conditions
- Current observations and environment feedback always override this skill