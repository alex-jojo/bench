# promotion-assignment-based-on-order-conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the promotion based on the order's attributes, evaluating conditions in sequence and applying the first true condition or default.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b) and the order includes a store-brand item (e). If both are true, apply "CNY 20 off".
3. If not, check if the subtotal is ≥ CNY 200 (d) or the order was placed on Saturday/Sunday (f). If either is true, apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od08-h07**: "Free shipping" for weekend orders (f).
- **OD-od08-h14**: "Free shipping" for subtotal ≥ 200 (d).
- **Condition-Order-Driven Promotion Assignment**: Sequential evaluation of conditions.
- **OD-od08-h03**: "Free shipping" for non-app orders (c false) with subtotal ≥ 200 (d).

## Execution Checklist
- **Check a (first order)**: True (prior_completed_orders = 0) → Apply "Double points".
- **Check b (member) and e (store-brand item)**: Both true, but a is already true → Skip.
- **Check d (subtotal ≥ 200) or f (weekend)**: Both false → Skip.
- **Default**: "No promotion" not applicable as a is true.

## Cautions
- Ensure conditions are evaluated in strict order.
- Avoid conflating overlapping facts (e.g., a and b).
- Verify that "Double points" is the correct promotion for first-order customers.