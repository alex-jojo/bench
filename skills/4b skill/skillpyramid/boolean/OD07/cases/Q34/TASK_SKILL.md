# Promotion Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the store's promotion based on order characteristics by evaluating three conditions in sequence, using the first true condition or default if none apply.

## Possible Strategies
1. Check if the order is a first order (a).  
2. Check if the order was placed via app (c) or has a subtotal ≥200 (d).  
3. Check if the order includes a store-brand item (e) or was placed on Saturday (f).  
Apply the promotion corresponding to the first true condition, or default if none are true.

## Retrieved Lessons
- **OD-od07-h08**: If the order is placed via app (c) and has a subtotal ≥200 (d), apply "CNY 20 off".  
- **OD-od07-h13**: If the order is placed on Saturday (f), apply "Free shipping".  
- **OD-od07-h17**: If the order meets condition (d) (subtotal ≥200), apply "CNY 20 off" even if other conditions are false.

## Execution Checklist
1. **Check condition a (first order)**:  
   - Fact: `prior_completed_orders = 2` → **False**.  
2. **Check condition (c OR d)**:  
   - `order_channel = "Website"` → **c is false**.  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` → **d is true**.  
   - **Condition (c OR d) is true → Apply "CNY 20 off"**.  
3. **Check condition (e OR f)**:  
   - `product_brands = "Third-party brands only"` → **e is false**.  
   - `order_day = "Wednesday"` → **f is false**.  

## Cautions
- Conditions are evaluated in strict order. If (c OR d) is true, the promotion is determined by that condition.  
- Ensure all six facts (a–f) are used exactly once across conditions.  
- If the default ("No promotion") contradicts feedback, re-evaluate condition logic (e.g., untested combinations like membership + Saturday).  
- In this case, the correct promotion is "CNY 20 off" due to condition (d) being true.  
Current observations and environment feedback always override this skill.