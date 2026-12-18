# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions (a, d, f) in sequence. Apply the first true condition's promotion; if all are false, use the default "No promotion".

## Possible Strategies
1. Check if the order is a first order (a = true).
2. If not, verify the subtotal meets the CNY 200 threshold (d = true).
3. If not, confirm order placement on weekend (f = true).
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od04-h06**: "Double points" applies when a = true and e = true (but e is false here).
- **check-subtotal-threshold**: If d = true (subtotal ≥ CNY 200), apply "Double points".
- **od-od04-h09**: "Double points" applies when a = true and b = true (but a and b are false here).
- **od-od04-h19**: "Double points" applies when f = true and d = true (but f is false here).

## Execution Checklist
1. **Check Condition a (First Order)**:  
   - `prior_completed_orders` = 2 → **a = false**.  
   - Skip to next condition.

2. **Check Condition d (Subtotal ≥ CNY 200)**:  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 218 ≥ 200 → **d = true**.  
   - Apply "Double points" promotion (via `check-subtotal-threshold`).

3. **Check Condition f (Weekend Order)**:  
   - `order_day` = "Wednesday" → **f = false**.  
   - Skip to default.

4. **Default**:  
   - If all conditions false, select "No promotion".

## Cautions
- Conditions must be evaluated in strict order (a → d → f).  
- Ensure accurate mapping between conditions and promotions.  
- Verify that all six facts (a, b, c, d, e, f) are uniquely assigned to conditions.  
- "Double points" is applied when d = true, even if other conditions (a, e, f) are false.  
- "CNY 20 off" or "Free shipping" are not triggered in this scenario.  
- The default "No promotion" is only used if all three conditions are false.  

Current observations and environment feedback always override this skill.