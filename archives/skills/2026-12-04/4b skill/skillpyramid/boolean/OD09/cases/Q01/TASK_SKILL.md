# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions, prioritizing the first true condition in a predefined sequence.

## Possible Strategies
1. Check if the customer is a first-order member (a and b true) → apply "Double points".
2. Check if the order was placed via app (c true) and subtotal ≥ CNY 200 (d true) → apply "CNY 20 off".
3. Check if the order includes a store-brand item (e true) and was placed on Saturday/Sunday (f true) → apply "Free shipping".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- **OD-od09-h05**: "Double points" applies when a and b are true (first-order member).
- **OD-od09-h18**: "CNY 20 off" applies when c and d are true (app + subtotal ≥200).
- **OD-od09-h19**: "Double points" applies when d is true (subtotal ≥200) and no higher-priority condition is met.

## Execution Checklist
1. **Check a and b**: Is the customer a first-order member?  
   - a = true (prior_completed_orders = 0)  
   - b = true (membership_status = "Member")  
   → **Apply "Double points"**.

2. **Check c and d**: If a and b are false, check if the order was placed via app (c) and subtotal ≥200 (d).  
   - c = false (order_channel = "Website")  
   → Skip this condition.

3. **Check e and f**: If a and b are false, check if the order includes a store-brand item (e) and was placed on weekend (f).  
   - e = false (product_brands = "Third-party brands only")  
   → Skip this condition.

## Cautions
- Conditions must be evaluated in strict order.  
- "Double points" takes precedence over "CNY 20 off" if both apply.  
- "Free shipping" is only applicable if e and f are true.  
- Current observations and environment feedback always override this skill.