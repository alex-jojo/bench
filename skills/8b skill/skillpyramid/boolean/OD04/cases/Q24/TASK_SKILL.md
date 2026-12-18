# Promotion Decision Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition or default when all conditions are false.

## Possible Strategies
Evaluate the three ordered conditions in sequence:
1. Check if the order meets the first condition (first order or membership status)
2. Check if the order meets the second condition (app channel or subtotal threshold)
3. Check if the order meets the third condition (store-brand item or Saturday/Sunday placement)

## Retrieved Lessons
- **od-od04-h09**: Use first order (a) and membership (b) for promotion evaluation
- **od-od04-h19**: Use Saturday/Sunday (f) with subtotal threshold (d) check
- **check-subtotal-threshold**: Validate CNY 200 subtotal requirement

## Execution Checklist
1. **Check first condition**: 
   - Is the customer's first order (a)? 
   - Is the membership status "Member" (b)? 
   - If both a and b are true, apply "Double points".
2. **Check second condition**:
   - Was the order placed on Saturday/Sunday (f)? 
   - Is the subtotal ≥ CNY 200 (d)? 
   - If either is true, apply "Double points".
3. **Check third condition**:
   - Does the order include a store-brand item (e)? 
   - Was the order placed through the app (c)? 
   - If either is true, apply "Free shipping".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure correct condition ordering: first order/membership > subtotal/weekend > store-brand/app.
- Verify subtotal threshold evaluation using check-subtotal-threshold.
- Saturday/Sunday promotions require both day check and subtotal validation.
- "Double points" overrides other conditions when applicable.

Current observations and environment feedback always override this skill.