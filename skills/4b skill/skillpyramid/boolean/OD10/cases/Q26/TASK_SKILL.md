# Promotion Sequential Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order attributes to determine the applicable store promotion based on sequential condition checks.

## Possible Strategies
1. Check if the first condition (a AND b) is true. If true, apply "Double points".
2. If the first condition is false, check the second condition (d AND e). If true, apply "CNY 20 off".
3. If the second condition is false, check the third condition (c AND f). If true, apply "Free shipping".
4. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- OD-od10-h16: Apply "CNY 20 off" when d (subtotal ≥ CNY 200) is true and e (store-brand item) is true.
- OD-od10-h08: Sequential condition evaluation with AND logic.
- od-od10-h03: Promotion hierarchy based on sequential conditions.

## Execution Checklist
1. Check if the customer is a first-order buyer (a) and a member (b). 
   - a = false (prior orders = 2)
   - b = false (membership status = "Regular customer")
   - Condition 1 (a AND b) = false

2. Check if the subtotal meets the threshold (d) and includes a store-brand item (e).
   - d = true (218 ≥ 200)
   - e = true (product_brands = "Includes a store-brand item")
   - Condition 2 (d AND e) = true → Apply "CNY 20 off"

3. Check if the order was placed via the app (c) and on a weekend (f).
   - c = true (order_channel = "App")
   - f = false (order_day = "Wednesday")
   - Condition 3 (c AND f) = false

## Cautions
- Conditions must be evaluated in order. 
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Current observations and environment feedback always override this skill.