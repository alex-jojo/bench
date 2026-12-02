# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's conditions, evaluating them in the specified order. The promotion is determined by the first true condition, or the default if none are met.

## Possible Strategies
1. Check if the first order (a), app (c), and subtotal ≥ CNY 200 (d) are all true. If so, apply "CNY 20 off".
2. If the above is false, check if the order was placed via the app (c) and includes a store-brand item (e). If both are true, apply "Double points" unless the membership status (b) is true and is the first condition.
3. If neither of the above conditions are met, apply the default promotion ("No promotion").

## Retrieved Lessons
- **OD-od09-h06**: Applies "Double points" when the order is placed via the app (c) and includes a store-brand item (e), unless the membership status (b) is true and is the first condition.
- **OD-od09-h13**: Applies "CNY 20 off" when the customer is a member (b) and the order includes a store-brand item (e), after checking the "CNY 20 off first condition".
- **cny-20-off-first-condition**: Applies "CNY 20 off" when the first order (a), app (c), and subtotal ≥ CNY 200 (d) are all true and evaluated first.

## Execution Checklist
- **Check condition a (first order)**: True (prior_completed_orders = 0).
- **Check condition b (membership status)**: False ("Regular customer").
- **Check condition c (app)**: True (order_channel = "App").
- **Check condition d (subtotal ≥ CNY 200)**: False (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86).
- **Check condition e (store-brand item)**: True (product_brands = "Includes a store-brand item").
- **Check condition f (weekend order)**: True (order_day = "Saturday").

**Decision Points**:
1. Condition a, c, d: False (d is false).
2. Condition c and e: True (c = true, e = true).
3. Membership status (b) is false, so "Double points" applies.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b/e → c/d).
- Verify that each fact is used exactly once across the three conditions.
- If the membership status is true and is the first condition, "Double points" may override other promotions.
- The default promotion ("No promotion") is only applied if none of the conditions are met.