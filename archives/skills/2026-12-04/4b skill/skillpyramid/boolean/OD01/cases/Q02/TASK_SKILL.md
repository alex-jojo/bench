# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order by evaluating conditions in priority order and applying the first true condition, or defaulting to "No promotion" if none apply.

## Possible Strategies
1. Check if the order includes a store-brand item (e) and was placed on a weekend (f). If both are true, apply "CNY 20 off".
2. If not, check if the subtotal meets the threshold (d) and includes a store-brand item (e). If both are true, apply "Free shipping".
3. If not, check if the customer is a member (b) and placed the order through the app (c). If both are true, apply "Double points".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od01-h19**: "Double points" applies when the customer is a member (b) and the order includes a store-brand item (e). However, in this case, the customer is not a member (b is false), so this does not apply.
- **OD-od01-h02**: "CNY 20 off" applies when the order includes a store-brand item (e) and was placed on a weekend (f). The order was placed on Wednesday (f is false), so this does not apply.
- **OD-od01-h05**: "CNY 20 off" applies when the subtotal meets the threshold (d). The subtotal is 86 CNY (d is false), so this does not apply.
- **evaluate-promotion-conditions**: Conditions must be evaluated in strict order (a → b/c → d/e → f). If all conditions are false, default to "No promotion".

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - Prior completed orders = 2 → **False**.
2. **Check condition b and c**: Is the customer a member (b) and placed the order through the app (c)?  
   - Membership status = "Regular customer" (b is false) → **False**.
3. **Check condition d and e**: Is the subtotal ≥ 200 (d) and includes a store-brand item (e)?  
   - Subtotal = 86 CNY (d is false) → **False**.
4. **Check condition f**: Was the order placed on a weekend?  
   - Order day = Wednesday (f is false) → **False**.
5. **Default**: All conditions are false → Apply **"No promotion"**.

## Cautions
- Ensure conditions are checked in strict order (a → b/c → d/e → f).
- Verify that all six facts (a, b, c, d, e, f) are uniquely assigned across conditions.
- The correct label remains unknown if feedback is incorrect, so double-check all conditions.