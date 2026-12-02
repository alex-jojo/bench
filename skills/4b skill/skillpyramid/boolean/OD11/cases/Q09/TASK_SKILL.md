# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and was placed on Saturday (f). If both are true, apply "Double points".
2. If the first condition is false, check if the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e). If both are true, apply "CNY 20 off".
3. If the first two conditions are false, check if the customer is a member (b) and placed via the app (c). If both are true, apply "Double points".
4. If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od11-h07**: If the order includes a store-brand item (e) and is placed on Saturday (f), apply "Double points".
- **OD-od11-h04**: If the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e), apply "CNY 20 off".
- **OD-od11-h18**: If the customer is a member (b) and placed via the app (c), apply "Double points".

## Execution Checklist
1. **Check if e (store-brand item) and f (Saturday) are true**:
   - If true → Apply "Double points".
   - If false → Proceed to next condition.
2. **Check if d (subtotal ≥ 200) and e (store-brand item) are true**:
   - If true → Apply "CNY 20 off".
   - If false → Proceed to next condition.
3. **Check if b (member) and c (app) are true**:
   - If true → Apply "Double points".
   - If false → Proceed to next condition.
4. **Default**:
   - If none of the conditions are met → Apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order of priority (e and f first, then d and e, then b and c).
- Verify that each fact (a, b, c, d, e, f) is used exactly once across the three conditions.
- The customer's membership status (b) and first-order status (a) do not directly influence the promotion in this case.
- The subtotal (d) and store-brand item (e) are critical for determining "CNY 20 off", but only if the first condition (e and f) is false.