# Promotion Selection Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion for an order based on first-order status, membership, app usage, subtotal, store-brand items, and order day.

## Possible Strategies
Evaluate conditions in order of priority (a, b, c, d, e, f). The first true condition dictates the promotion; if none are true, use the default.

## Retrieved Lessons
- **OD-od01-h11**: First order (a = true) → "Double points"
- **OD-od01-h17**: Subtotal ≥ CNY 200 (d = true) → "CNY 20 off"
- **OD-od01-h15**: Membership (b = true) + Saturday (f = true) → "Free shipping"

## Execution Checklist
1. **Check if the order is a first order (a = true)**:  
   - **True**: Apply "Double points".  
   - **False**: Proceed to next condition.  

2. **Check if the customer is a member (b = true)**:  
   - **True**: Proceed to next condition.  
   - **False**: Proceed to next condition.  

3. **Check if the order was placed via app (c = true)**:  
   - **True**: Proceed to next condition.  
   - **False**: Proceed to next condition.  

4. **Check if the subtotal is ≥ CNY 200 (d = true)**:  
   - **True**: Apply "CNY 20 off".  
   - **False**: Proceed to next condition.  

5. **Check if the order includes a store-brand item (e = true)**:  
   - **True**: Apply "Double points".  
   - **False**: Proceed to next condition.  

6. **Check if the order was placed on Saturday/Sunday (f = true)**:  
   - **True**: Apply "Free shipping".  
   - **False**: Apply "No promotion".  

## Cautions
- Conditions must be evaluated in the specified order. Overlooking earlier conditions may lead to incorrect promotions.  
- Verify all facts are accounted for in the three conditions.  
- The first true condition takes precedence over subsequent ones.  

Current observations and environment feedback always override this skill.