# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on the order's conditions.

## Possible Strategies
Evaluate the three conditions in sequence: (1) first order (a), (2) membership and app (b and c), (3) subtotal, store-brand, or weekend (d or e or f). Apply the first true condition; default to "No promotion" if none are met.

## Retrieved Lessons
- If the order has a subtotal ≥ CNY 200 **and** includes a store-brand item, apply **"CNY 20 off"** (OD-od03-h04).
- If the order is placed on Saturday or Sunday (f) and no other conditions are met, apply **"Free shipping"** (OD-od03-h11).
- If the customer is a first-order (a), apply **"Double points"** (OD-od03-h14).

## Execution Checklist
1. **Check condition a (first order):**  
   - If true, apply **"Double points"**.  
   - If false, proceed to the next condition.

2. **Check condition b and c (membership and app):**  
   - If true, apply **"Double points"**.  
   - If false, proceed to the next condition.

3. **Check condition d or e or f (subtotal, store-brand, or weekend):**  
   - If **d and e** (subtotal ≥ 200 and store-brand item) are true, apply **"CNY 20 off"**.  
   - If **f** (weekend) is true, apply **"Free shipping"**.  
   - If none of the above, apply **"No promotion"**.

## Cautions
- Conditions must be evaluated in strict order.  
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.  
- If the first true condition is not met, proceed to the next condition.  
- The default "No promotion" applies only if none of the conditions are met.

Current observations and environment feedback always override this skill.