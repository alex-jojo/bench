# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order conditions evaluated in sequence.

## Possible Strategies
Evaluate the order conditions in the specified order (a, b, c, d, e, f). The first true condition determines the promotion. If no conditions are true, use the default "No promotion".

## Retrieved Lessons
- If the subtotal is ≥ CNY 200 (d), the promotion is "CNY 20 off" (OD-od12-h03, OD-od12-h07).
- If the order includes a store-brand item (e), the promotion could be "CNY 20 off" or "Double points" depending on other conditions.
- The first true condition in the sequence (a, b, c, d, e, f) determines the promotion.

## Execution Checklist
1. Check if the customer is a first-time order (a): false (prior orders = 2)
2. Check if the customer is a member (b): false (membership = "Regular customer")
3. Check if the order was placed via the app (c): false (order channel = "Website")
4. Check if the subtotal is ≥ CNY 200 (d): true (218 CNY)
5. Check if the order includes a store-brand item (e): true
6. Check if the order was placed on Saturday/Sunday (f): false (Wednesday)

Apply the first true condition (d: subtotal ≥ 200) which triggers "CNY 20 off".

## Cautions
- Ensure conditions are evaluated in order.
- Verify that the facts match the current order.
- If the first true condition is not clear, use the default "No promotion".