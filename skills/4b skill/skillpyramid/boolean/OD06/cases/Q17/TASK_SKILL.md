# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the store's options based on the order's attributes and the evaluation of three prioritized conditions.

## Possible Strategies
Evaluate the three conditions in order of priority: 
1. Check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). 
2. Check if the order was placed on Saturday or Sunday (f). 
3. Check if the order includes a store-brand item (e). 
If none of the conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od06-h05**: Membership (b) and subtotal (d) → "Double points".
- **OD-od06-h16**: Order on Saturday (f) → "Free shipping".
- **OD-od06-h03**: Store-brand item (e) → "Free shipping".

## Execution Checklist
1. **Check Membership and Subtotal**: 
   - Is the customer a member (b)? ✅ True.
   - Is the subtotal ≥ CNY 200 (d)? ✅ True.
   - **Condition 1 is true → Apply "Double points"**.

2. **Check Order Day (if needed)**: 
   - Is the order on Saturday/Sunday (f)? ✅ True.
   - **Condition 2 is not evaluated because Condition 1 is already true**.

3. **Check Store-Brand Item (if needed)**: 
   - Does the order include a store-brand item (e)? ✅ True.
   - **Condition 3 is not evaluated because Condition 1 is already true**.

## Cautions
- Conditions are evaluated in strict order. Even if multiple conditions could apply, the first true condition takes precedence.
- Conflicting facts (e.g., Saturday and store-brand item) do not override earlier conditions.
- Always verify the order's attributes against the exact conditions described in the task.