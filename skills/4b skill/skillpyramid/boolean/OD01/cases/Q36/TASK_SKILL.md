# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the correct promotion based on order characteristics, prioritizing conditions in the sequence: (membership + store-brand item) → (subtotal ≥ 200) → (weekend placement).

## Possible Strategies
1. Check if the customer is a member (b) and the order includes a store-brand item (e). If true, apply "Double points".
2. If the first condition fails, check if the merchandise subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If the second condition fails, check if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions fail, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h19**: "Double points" applies when membership (b) and store-brand item (e) are both true.
- **OD-od01-h05**: "CNY 20 off" applies when subtotal ≥ CNY 200 (d) is true.
- **OD-od01-h02**: "Free shipping" applies when order is placed on a weekend (f).

## Execution Checklist
1. **Check membership status (b)**: Is the customer a "Member"?  
   - Yes → Proceed to check if order includes store-brand item (e).
   - No → Skip to next condition.

2. **Check store-brand item (e)**: Does the order include a store-brand item?  
   - Yes → Apply "Double points" promotion.  
   - No → Skip to next condition.

3. **Check subtotal threshold (d)**: Is the merchandise subtotal ≥ CNY 200?  
   - Yes → Apply "CNY 20 off" promotion.  
   - No → Skip to next condition.

4. **Check weekend placement (f)**: Was the order placed on Saturday or Sunday?  
   - Yes → Apply "Free shipping" promotion.  
   - No → Apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Prioritize (b and e) over other conditions.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- The "No promotion" default applies only when all conditions are false.
- The order day in this case is "Wednesday", so the weekend check (f) is irrelevant here.