# Promotion Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order-specific conditions and facts, using a sequential evaluation of three conditions.

## Possible Strategies
Evaluate the order's conditions in sequence, using the first true condition to select the promotion. If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od10-h16**: Apply "CNY 20 off" when merchandise subtotal meets criteria (d = true).
- **OD-od10-h08**: Check conditions (a AND c), (b AND d), (e AND f) in sequence.
- **OD-od10-h10**: Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.

## Execution Checklist
1. **Check Condition 1 (a AND c)**:  
   - a = This is the customer's first order? (False, since prior_completed_orders = 2)  
   - c = Order placed via app? (False, order_channel = "Website")  
   - **Result**: False  

2. **Check Condition 2 (b AND d)**:  
   - b = Membership status is "Member"? (False, status = "Regular customer")  
   - d = Merchandise subtotal ≥ CNY 200? (True, 218 CNY)  
   - **Result**: False  

3. **Check Condition 3 (e AND f)**:  
   - e = Order includes store-brand item? (True, product_brands = "Includes a store-brand item")  
   - f = Order placed on Saturday/Sunday? (False, order_day = "Wednesday")  
   - **Result**: False  

4. **Default Promotion**:  
   - All conditions are false → Apply "No promotion".

## Cautions
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions.  
- Prioritize the first true condition in the sequence.  
- If the order meets d (subtotal ≥ 200) but b is false, "CNY 20 off" is not applied unless b is true.  
- Environment feedback always overrides this skill.