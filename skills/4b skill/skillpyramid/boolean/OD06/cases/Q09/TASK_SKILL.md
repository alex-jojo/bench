# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the four options based on the order's conditions, prioritizing the first true condition in the specified order.

## Possible Strategies
Evaluate the order's conditions in the following priority sequence:
1. First order status (a) and app usage (c)
2. Saturday/Sunday placement (f) and store-brand item (e)
3. Subtotal threshold (d) and membership status (b)

Apply the promotion corresponding to the first true condition. If none are true, default to "No promotion".

## Retrieved Lessons
- **OD-od06-h16**: Saturday (f) triggers "Free shipping".
- **OD-od06-h03**: First true condition determines the promotion.
- **OD-od06-h05**: Membership (b) and subtotal (d) influence "Double points".

## Execution Checklist
1. **Check first order status (a)**: True (order is first order).
2. **Check Saturday/Sunday placement (f)**: True (order placed on Saturday).
3. **Check subtotal threshold (d)**: False (subtotal is 86 CNY).
4. **Check membership status (b)**: False (customer is "Regular customer").
5. **Check store-brand item (e)**: True (order includes store-brand item).

**Decision Points**:
- If (a and c) is true → Apply "Double points".
- If (e and f) is true → Apply "Free shipping".
- If (d and b) is true → Apply "CNY 20 off".
- If all conditions false → Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the specified order.
- Verify that all six facts are used exactly once across conditions.
- Confirm that the correct condition is the first true one.
- Environment feedback always overrides the generated skill.