# Promotion Selection for Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct promotion from the given options based on the order's attributes and condition evaluation.

## Possible Strategies
Evaluate the order's attributes against the three conditions in sequence. If none are met, apply the default promotion. The conditions and default map to four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Retrieved Lessons
- **OD-od08-h14**: Applies "Free shipping" when merchandise subtotal ≥ 200 CNY.
- **OD-od08-h03**: Applies "Free shipping" when subtotal ≥ 200 CNY and order not placed via app.
- **Condition-Order-Driven Promotion Assignment**: Uses sequential condition evaluation to determine promotions.

## Execution Checklist
1. **Check Condition a**: Is this the customer's first order? (prior_completed_orders = 0)  
   - If true, apply "Double points".  
   - If false, proceed to next condition.

2. **Check Condition d**: Is the merchandise subtotal ≥ 200 CNY?  
   - If true, apply "Free shipping".  
   - If false, proceed to next condition.

3. **Check Condition e**: Does the order include a store-brand item?  
   - If true, apply "CNY 20 off".  
   - If false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in order (a → d → e).  
- If the order was placed via the app (c = true), verify if "Free shipping" applies based on the subtotal.  
- Current observations and environment feedback always override this skill.