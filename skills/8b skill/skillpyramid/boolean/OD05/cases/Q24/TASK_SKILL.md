# Promotion Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) and applying the corresponding promotion label.

## Possible Strategies
1. Check if the order is the customer's first order (a).
2. Verify if the subtotal meets the threshold (d).
3. Confirm if the order was placed on a weekend (f).
4. Assign promotions based on the first true condition; default to "No promotion" if all are false.

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions a, d, f for promotion evaluation.
- **od-od05-h13**: Map condition d to "CNY 20 off".
- **od-od05-h16**: Use a reusable condition evaluator for priority logic.

## Execution Checklist
- **Check Condition a**: Is this the customer's first order?  
  - `prior_completed_orders` = 2 → **False**.
- **Check Condition d**: Is the subtotal ≥ CNY 200?  
  - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**.
- **Check Condition f**: Was the order placed on a weekend?  
  - `order_day` = "Saturday" → **True**.
- **Assign Promotion**:  
  - First true condition is **f** → Apply **"Free shipping"**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → d → f).  
- Verify that the subtotal and order day are correctly interpreted.  
- Avoid assuming conditions not explicitly stated in the order.  
- The default "No promotion" applies only if all conditions are false.  

Current observations and environment feedback always override this skill.