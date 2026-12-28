# Promotion Decision Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions related to the customer's order history, membership status, order channel, subtotal, product type, and order day.

## Possible Strategies
Evaluate the order against the three priority conditions in sequence. If none are met, apply the default promotion. The conditions are evaluated in the order of a (first order), b (member status), c (order channel), d (subtotal), e (store-brand item), and f (order day). The first true condition dictates the promotion, otherwise the default is used.

## Retrieved Lessons
- **OD-od07-h09**: First order (a) triggers "CNY 20 off".
- **OD-od07-h02**: Subtotal ≥200 (d) triggers "Free shipping".
- **OD-od07-h14**: Weekend (f) triggers "Free shipping".
- **CNY-20-OFF-PROMOTION**: If (b AND e) is true, apply "CNY 20 off".

## Execution Checklist
1. **Check if the order is a first order (a)**: False (prior_completed_orders = 2).
2. **Check if the customer is a member (b) and the order includes a store-brand item (e)**: True (b = true, e = true).
   - Apply "CNY 20 off".
3. **If the above condition is false, check if the subtotal meets the threshold (d)**: True (d = true), but this is not the first true condition.
4. **If the above condition is false, check if the order was placed on a weekend (f)**: False (order_day = Wednesday).

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that the correct facts are applied to the conditions.
- Confirm that the default is used only when all conditions are false.
- If (b AND e) is true, "CNY 20 off" applies regardless of other conditions.
- The default "No promotion" is used only when none of the conditions are met.