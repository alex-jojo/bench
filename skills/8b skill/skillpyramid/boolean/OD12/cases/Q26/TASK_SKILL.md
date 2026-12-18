# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion based on the order's characteristics by evaluating conditions in sequence, applying the first true condition's promotion. If none apply, use the default.

## Possible Strategies
1. Check if the order meets the first condition (e.g., store-brand item).
2. If not, check the second condition (e.g., subtotal threshold).
3. If not, check the third condition (e.g., weekend purchase).
4. If none apply, use the default promotion.

## Retrieved Lessons
- **OD-od12-h20**: Apply "Free shipping" if the order includes a store-brand item and was placed on a weekend.  
- **OD-od12-h13**: Apply "CNY 20 off" if the customer is a member and placed the order on a weekend.  
- **OD-od12-h10**: Apply "Double points" if the customer has no prior orders.  
- **OD-od12-h02**: Prioritize conditions in the order [b, c, a, f, d, e], mapping "CNY 20 off" to membership (b) or app usage (c).

## Execution Checklist
1. **Check if the order includes a store-brand item (e)**:  
   - If true, evaluate if the order was placed on a weekend (f).  
   - If both e and f are true, apply **"Free shipping"**.  
   - If only e is true, check subsequent conditions.  
2. **Check if the subtotal meets the threshold (d ≥ CNY 200)**:  
   - If true, apply **"CNY 20 off"**.  
3. **Check if the order was placed through the app (c)**:  
   - If true, apply **"CNY 20 off"**.  
4. **If all conditions fail**, apply **"No promotion"** as the default.  

## Cautions
- Conditions must be evaluated in strict order.  
- "CNY 20 off" takes precedence over "Free shipping" if both conditions (b/c) are met.  
- Ensure correct mapping of facts to conditions.  
- The default applies only if all conditions are false.