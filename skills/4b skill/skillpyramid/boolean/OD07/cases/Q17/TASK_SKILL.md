# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions.

## Possible Strategies
Evaluate conditions in order:  
1. **First order (a)**: If true, apply "Double points".  
2. **App (c) and subtotal ≥200 (d)**: If true, apply "CNY 20 off".  
3. **Store-brand item (e) and Saturday (f)**: If true, apply "Free shipping".  
Default: "No promotion" if none of the conditions are met.

## Retrieved Lessons
- **OD-od07-h08**: "CNY 20 off" applies when app (c) and subtotal ≥200 (d) are true.  
- **OD-od07-h04**: "CNY 20 off" applies when store-brand (e) and Saturday (f) are true.  
- **OD-od07-h13**: "Free shipping" applies when order is placed on Saturday (f).  

## Execution Checklist
1. **Check if a (first order)** is true:  
   - This order has 2 prior orders → **false**.  
2. **Check if c (app) and d (subtotal ≥200)** are true:  
   - App is true, subtotal is 218 → **true**. Apply "CNY 20 off".  
   - No further checks needed.  

## Cautions
- Conditions must be evaluated in strict order.  
- Overlapping facts (e.g., e and f) only trigger if both are true.  
- Feedback overrides the skill; always verify with environment responses.