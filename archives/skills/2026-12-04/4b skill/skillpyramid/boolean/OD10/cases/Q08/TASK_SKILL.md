# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and the defined conditions.

## Possible Strategies
1. Check if the first condition (a AND e) is true:  
   - a = first order (prior_completed_orders = 0)  
   - e = store-brand item (product_brands = "Third-party brands only" → false)  
   - Since e is false, this condition is false.  

2. Check if the second condition (b AND d) is true:  
   - b = membership status is "Member" (true)  
   - d = merchandise subtotal ≥ CNY 200 (218 → true)  
   - Both facts are true, so this condition is true.  

3. Check if the third condition (f) is true:  
   - f = order placed on Saturday/Sunday (order_day = "Wednesday" → false)  
   - This condition is false.  

Apply the promotion corresponding to the first true condition. Since the second condition is true, the promotion is "CNY 20 off".

## Retrieved Lessons
- **OD-od10-h03**: When membership (b) and subtotal ≥ 200 (d) are both true, apply "CNY 20 off".  
- **OD-od10-h16**: If subtotal (d), store-brand item (e), and weekend (f) are all true, apply "CNY 20 off". However, in this case, e is false, so the second condition takes precedence.  
- **OD-od10-h05**: Weekend (f) triggers "Free shipping", but this is not the first true condition here.  

## Execution Checklist
1. **Check first condition (a AND e)**:  
   - a = true (prior_completed_orders = 0)  
   - e = false (product_brands = "Third-party brands only")  
   - **Result**: Condition false.  

2. **Check second condition (b AND d)**:  
   - b = true (membership_status = "Member")  
   - d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)  
   - **Result**: Condition true → Apply "CNY 20 off".  

3. **Check third condition (f)**:  
   - f = false (order_day = "Wednesday")  
   - **Result**: Condition false.  

## Cautions
- Conditions must be evaluated in strict order.  
- Ensure each fact (a, b, c, d, e, f) is used exactly once across the three conditions.  
- The default "No promotion" applies only if all three conditions are false.  
- Verify that the order's attributes match the required facts for each condition.