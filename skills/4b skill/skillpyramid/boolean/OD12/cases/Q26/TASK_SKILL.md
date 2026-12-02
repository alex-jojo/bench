# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions evaluated in sequence.

## Possible Strategies
Evaluate conditions in the specified order: first check if (a AND b) is true, then check if (b OR e) is true, then check if (d AND (c OR f)) is true. Apply the promotion corresponding to the first true condition. If none apply, use "No promotion".

## Retrieved Lessons
- **OD-od12-h17**: If the customer is a first-order member (a AND b), apply "Double points".
- **OD-od12-h07**: If the customer is a member (b) or includes a store-brand item (e), apply "CNY 20 off".
- **OD-od12-h10**: If the subtotal is ≥200 (d) and the order is via app (c) or placed on weekend (f), apply "Free shipping".

## Execution Checklist
1. **Check Condition 1**: Is the customer a first-order member (a AND b)?  
   - a = first order (prior_completed_orders = 0)? No (prior_completed_orders = 2).  
   - b = member? No (membership_status = "Regular customer").  
   - Condition 1 is **false**.

2. **Check Condition 2**: Is the customer a member (b) or includes a store-brand item (e)?  
   - b = false.  
   - e = true (product_brands = "Includes a store-brand item").  
   - Condition 2 is **true**. Apply "CNY 20 off".

3. **Check Condition 3**: Is the subtotal ≥200 (d) and the order is via app (c) or placed on weekend (f)?  
   - d = true (218 ≥ 200).  
   - c = true (order_channel = "App").  
   - f = false (order_day = "Wednesday").  
   - Condition 3 is **true** but is **not evaluated** since Condition 2 is already true.

## Cautions
- Conditions must be evaluated in strict order.  
- Verify fact assignments match order details.  
- "CNY 20 off" applies if (b OR e) is true, even if other conditions (like d AND (c OR f)) are also true.  
- "No promotion" is the default if none of the conditions apply.  

Current observations and environment feedback always override this skill.