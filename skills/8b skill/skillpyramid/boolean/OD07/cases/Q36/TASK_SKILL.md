# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition among three ordered criteria, defaulting to "No promotion" if none apply.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the three conditions (a, b, c, d, e, f) sequentially.
2. **Map Conditions to Promotions**: Use the first true condition to determine the promotion (e.g., "CNY 20 off" for d, "Free shipping" for e/f).
3. **Default to No Promotion**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **OD-od07-h20**: Subtotal ≥ CNY 200 (d) maps to "CNY 20 off".
- **OD-od07-h14**: Store-brand item (e) or weekend (f) maps to "Free shipping".
- **OD-od07-h09**: Weekend (f) maps to "CNY 20 off".
- **promotion-selection-logic**: Conditions must be evaluated in a predefined order, with the first true condition determining the promotion.

## Execution Checklist
1. **Check Condition 1**: Is the order a first order (a)?  
   - *False* (prior orders = 2).
2. **Check Condition 2**: Is the customer a member (b) or placed via app (c)?  
   - *True* (membership is "Member" and order channel is "App").
3. **Check Condition 3**: Is the subtotal ≥ CNY 200 (d), includes store-brand (e), or placed on weekend (f)?  
   - *True* (subtotal = CNY 218, includes store-brand item).
4. **Select Promotion**:  
   - *Condition 2 is true* → "Double points" was incorrect, so evaluate Condition 3.  
   - *Condition 3 is true* → "CNY 20 off" (from d) or "Free shipping" (from e).  
   - **Final Decision**: "CNY 20 off" (d is true and maps to this promotion).

## Cautions
- **Condition Order Matters**: Ensure conditions are evaluated in the correct sequence (a → b/c → d/e/f).
- **Avoid Overlapping Mappings**: If multiple conditions are true, use the first one in the evaluation order.
- **Default Rule**: "No promotion" applies only if all conditions are false.