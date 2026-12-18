# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's conditions, evaluating them in sequence and applying the first matching rule.

## Possible Strategies
Evaluate conditions in the following order: 
1. Check if the order was placed on Saturday/Sunday (f)
2. Verify the merchandise subtotal meets the CNY 200 threshold (d)
3. Confirm if this is the customer's first order (a)

If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- **od-od04-h19**: When an order is placed on Saturday/Sunday (f) and the subtotal meets the threshold (d), apply "Double points".
- **check-subtotal-threshold**: Validate the subtotal meets the CNY 200 threshold for promotions.
- **od-od04-h07**: If the first true condition is the subtotal threshold (d), apply "Double points"; if it's a store-brand item (e), apply "CNY 20 off"; if it's a weekend order (f), apply "Free shipping".

## Execution Checklist
1. **Check order day (f)**: 
   - If the order was placed on Saturday/Sunday, evaluate the subtotal using `check-subtotal-threshold`.
   - If subtotal ≥ CNY 200, apply **"Double points"**.
   - If subtotal < CNY 200, proceed to next condition.
2. **Check subtotal (d)**: 
   - If subtotal ≥ CNY 200, apply **"Double points"**.
3. **Check first order (a)**: 
   - If the customer has no prior orders, apply **"Double points"** if store-brand item (e) is true.
4. **Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in the exact order: f → d → a.
- Ensure the subtotal is calculated before discounts and shipping.
- Avoid assuming condition order from other benchmarks.
- If "Double points" is applied via multiple conditions (e.g., f and d), prioritize the first true condition in sequence.

Current observations and environment feedback always override this skill.