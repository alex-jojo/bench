# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on predefined conditions related to the customer's status, order method, subtotal, and day of the week.

## Possible Strategies
Evaluate the order's conditions in sequence. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- **OD-od11-h04**: If the subtotal is over CNY 200 and includes a store-brand item, apply "CNY 20 off".
- **OD-od11-h18**: If the customer is a member and ordered via the app, apply "Double points".
- **OD-od11-h10**: If none of the conditions are met, default to "No promotion".

## Execution Checklist
1. **Check Condition 1 (a)**: Is this the customer's first order?  
   - **False** (prior_completed_orders = 2).
2. **Check Condition 2 (b)**: Is the customer a member?  
   - **False** (membership_status = "Regular customer").
3. **Check Condition 3 (d and e)**: Is the subtotal over CNY 200 and includes a store-brand item?  
   - **False** (subtotal = 86, product_brands = "Third-party brands only").
4. **Check Condition 3 (f)**: Is the order placed on Saturday?  
   - **True** (order_day = "Saturday").
5. **Check for other condition combinations**:  
   - **False** (no other conditions are met based on the facts).
6. **Default to "No promotion"** if none of the conditions are met.

## Cautions
- Ensure conditions are evaluated in order. Conflicting examples require careful fact-checking against the order's specifics.
- The promotion "No promotion" is applied when none of the three conditions are met, even if some facts (like Saturday) are true.
- Always verify that the order's facts align with the conditions' logical structure.