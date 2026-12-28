# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion for an order based on first-order status, app usage, subtotal, and order day.

## Possible Strategies
Evaluate conditions in order: 
1. **a (first order)**: If true, apply "Double points".
2. **c (app) AND d (subtotal ≥ CNY 200)**: If true, apply "CNY 20 off".
3. **f (Saturday/Sunday)**: If true, apply "Free shipping".
4. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od01-h17**: Prioritizes subtotal (d) first, then first-order app (a and c), then weekend (f).
- **OD-od01-h15**: Checks membership (b) and weekend (f) after first-order app (a and c).
- **OD-od01-h18**: Uses weekend (f) as a third condition after first-order app (a and c).

## Execution Checklist
1. **Check if a is true** (first order):  
   - If true, apply **"Double points"**.  
   - Else, proceed to next condition.  
2. **Check if c (app) AND d (subtotal ≥ CNY 200)**:  
   - If true, apply **"CNY 20 off"**.  
   - Else, proceed to next condition.  
3. **Check if f (Saturday/Sunday)**:  
   - If true, apply **"Free shipping"**.  
   - Else, proceed to default.  
4. **Default**: Apply **"No promotion"** if all conditions are false.

## Cautions
- Ensure conditions are evaluated in the correct order: a → (c AND d) → f.  
- Overlapping rules (e.g., first-order app and weekend) must be resolved by checking conditions sequentially.  
- The order day (f) is a third condition and takes precedence only after a and (c AND d) are false.  

Current observations and environment feedback always override this skill.