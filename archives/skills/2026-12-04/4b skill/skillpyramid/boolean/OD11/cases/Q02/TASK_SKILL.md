# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's conditions.

## Possible Strategies
Evaluate the three conditions in order. If any condition is true, apply the corresponding promotion. If all are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od11-h18**: If a customer is a member (b) and placed via the app (c), apply "Double points".
- **OD-od11-h08**: If an order has a subtotal ≥ CNY 200 and includes a store-brand item, apply "CNY 20 off".
- **OD-od11-h14**: If none of the three conditions are met, default to "No promotion".

## Execution Checklist
1. **Check Condition a**: Is this the customer's first order?  
   - **False** (prior_completed_orders = 2).  
2. **Check Condition b & c**: Is the customer a Member (b) and placed via the app (c)?  
   - **False** (membership_status = "Regular customer").  
3. **Check Condition d & e**: Is the subtotal ≥ CNY 200 (d) and includes a store-brand item (e)?  
   - **False** (subtotal = 86 < 200).  
4. **Check Condition e & f**: Does the order include a store-brand item (e) and was placed on Saturday (f)?  
   - **False** (order_day = "Wednesday").  
5. **Default**: Apply "No promotion" as none of the conditions are met.

## Cautions
- Ensure conditions are checked in the correct order (a → b/c → d/e → f/e).
- The default "No promotion" applies only when all three conditions are false.
- Verify that all six facts (a, b, c, d, e, f) are used exactly once in the evaluation.