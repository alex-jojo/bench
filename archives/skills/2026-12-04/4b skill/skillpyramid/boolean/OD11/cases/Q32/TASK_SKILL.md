# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on the order's conditions and default.

## Possible Strategies
Evaluate the order's conditions in order of priority (a, b, c, d, e, f). If any condition is met, apply the corresponding promotion. Otherwise, use the default.

## Retrieved Lessons
- **OD-od11-h04**: If an order has a subtotal ≥ CNY 200 and includes a store-brand item, apply "CNY 20 off".
- **OD-od11-h18**: If a customer is a member and placed via the app, apply "Double points".
- **OD-od11-h14**: If none of the conditions are met, apply "No promotion".

## Execution Checklist
1. **Check Condition (d and e)**: Is the subtotal ≥ CNY 200 and does the order include a store-brand item?  
   - If true → Apply **"CNY 20 off"**.
2. **Check Condition (b and c)**: Is the customer a member and placed via the app?  
   - If true → Apply **"Double points"**.
3. **Check Condition (f)**: Is the order placed on Saturday or Sunday?  
   - If true → Apply **"Free shipping"**.
4. **Default**: If none of the above conditions are met → Apply **"No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order.  
- Verify that all six facts are used exactly once across the three conditions.  
- The order day (f) and membership status (b) are critical but may not always trigger promotions.  
- The subtotal (d) and store-brand item (e) are key for "CNY 20 off" but require both to be true.  
- If the first condition is not met, prioritize checking (b and c) next.  
- If all conditions fail, the default "No promotion" applies.  

Current observations and environment feedback always override this skill.