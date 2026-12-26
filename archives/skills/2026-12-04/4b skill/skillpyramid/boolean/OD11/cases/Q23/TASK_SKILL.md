# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's conditions.

## Possible Strategies
Evaluate the order's conditions in the following order:
1. Check if the customer is a first order (a) and a member (b) → "Double points"
2. Check if the order was placed via the app (c) and the subtotal is ≥ CNY 200 (d) → "CNY 20 off"
3. Check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f) → "Free shipping"
If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- If the order is a first order (a) and the customer is a member (b), apply "Double points" (OD-od11-h07).
- If the order includes a store-brand item (e) and was placed on Saturday (f), apply "Double points" (OD-od11-h07).
- If the order has a subtotal ≥ CNY 200 (d) and includes a store-brand item (e), apply "CNY 20 off" (OD-od11-h08).
- If the order is placed on Saturday/Sunday (f), apply "Free shipping" (OD-od11-h07).

## Execution Checklist
1. **Check if the order is a first order (a) and the customer is a member (b):**
   - If true, apply **"Double points"**.
   - If false, proceed to the next condition.
2. **Check if the order was placed via the app (c) and the subtotal is ≥ CNY 200 (d):**
   - If true, apply **"CNY 20 off"**.
   - If false, proceed to the next condition.
3. **Check if the order includes a store-brand item (e) and was placed on Saturday/Sunday (f):**
   - If true, apply **"Free shipping"**.
   - If false, default to **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the specified order (a → b → c → d → e → f).
- Verify that each fact is used exactly once across the three conditions.
- If the order meets multiple conditions, prioritize the first true condition in the sequence.
- The default "No promotion" applies only when none of the three conditions are met.