# Promotion Evaluation Schema

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the order's attributes by evaluating conditions in a predefined priority order.

## Possible Strategies
1. Evaluate conditions in the order: a (first order) > b (membership) > c (app) > d (subtotal ≥200) > e (store-brand) > f (weekend)
2. Apply the first true condition's mapped promotion
3. If all conditions are false, default to "No promotion"

## Retrieved Lessons
- The condition-order-prioritization-schema dictates the evaluation order and mapping of conditions to promotions
- "Double points" is triggered by app channel (c) and store-brand items (e) combination
- "CNY 20 off" is associated with subtotal ≥200 (d) and weekend (f)
- "Free shipping" is linked to app channel (c) when other conditions are not met
- "No promotion" is the default when all conditions are false

## Execution Checklist
1. Check if the order is a first order (a): False (prior orders = 2)
2. Check if the customer is a member (b): False (membership status = Regular customer)
3. Check if the order was placed via app (c): True (order_channel = App)
4. Check if subtotal ≥ CNY 200 (d): False (subtotal = 86 CNY)
5. Check if order includes store-brand item (e): False (product_brands = Third-party brands only)
6. Check if order was placed on weekend (f): False (order_day = Wednesday)
7. Since condition c (app) is true, apply "Free shipping" promotion
8. Verify no conflicting conditions (d, e, f) are true to avoid misapplication
9. Confirm "Free shipping" is the correct promotion based on condition prioritization

## Cautions
- Ensure conditions are evaluated in the correct order (a > b > c > d > e > f)
- Avoid applying promotions that conflict with higher-priority conditions
- The default "No promotion" only applies when all conditions are false
- Verify that the promotion mapping aligns with the condition-order-prioritization-schema

Current observations and environment feedback always override this skill.