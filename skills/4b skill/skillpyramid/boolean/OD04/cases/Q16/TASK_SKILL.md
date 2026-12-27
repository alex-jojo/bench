# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the store's promotion based on the order's conditions, applying the first true condition or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Check if the customer is a first-time orderer (a = true)
2. Check membership status (b = true)
3. Check if the order was placed through the app (c = true)
4. Check if the merchandise subtotal meets the threshold (d = true)
5. Check if the order includes a store-brand item (e = true)
6. Check if the order was placed on a weekend (f = true)

## Retrieved Lessons
- **OD-od04-h01**: First-order status and condition evaluation
- **OD-od04-h02**: CNY 20 off promotion logic (applies if d = true and e = false)
- **OD-od04-h16**: Default promotion fallback mechanism (applies if none of the conditions are met)

## Execution Checklist
1. **Check if a = true** (first-time orderer):  
   - If true, apply "Double points" promotion.  
   - If false, proceed to next condition.

2. **Check if b = true** (membership is "Member"):  
   - If true, apply "Free shipping" promotion.  
   - If false, proceed to next condition.

3. **Check if c = true** (order placed through the app):  
   - If true, apply "Free shipping" promotion.  
   - If false, proceed to next condition.

4. **Check if d = true** (merchandise subtotal ≥ CNY 200):  
   - If true and e = false (no store-brand item), apply "CNY 20 off" promotion.  
   - If false, proceed to next condition.

5. **Check if e = true** (order includes store-brand item):  
   - If true, apply "Double points" promotion.  
   - If false, proceed to next condition.

6. **Check if f = true** (order placed on Saturday/Sunday):  
   - If true, apply "Free shipping" promotion.  
   - If false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order, with each fact used exactly once across the three conditions.
- "Double points" takes precedence over other promotions if applicable.
- "CNY 20 off" applies only if the subtotal meets the threshold and no store-brand item is included.
- "Free shipping" applies to app orders or weekend orders, but only if other conditions are not met.
- If none of the conditions are true, default to "No promotion".

Current observations and environment feedback always override this skill.