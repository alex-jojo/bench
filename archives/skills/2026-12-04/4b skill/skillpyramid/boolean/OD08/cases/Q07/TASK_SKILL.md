# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions evaluated in sequence.

## Possible Strategies
Evaluate three ordered conditions: 
1. Check if the order includes a store-brand item (e). 
2. If not, check if the customer is a member (b) with subtotal ≥ CNY 200 (d). 
3. If not, check if the order is a first order (a) placed via the app (c). 
Apply the promotion from the first true condition; default to "No promotion" if none are met.

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritize store-brand item (e) as the first condition for "Double points".
- **OD-od08-h19**: Free shipping applies only if d (subtotal ≥ 200) and e (store-brand item) are both true, but this case fails due to d being false.
- **OD-od08-h05**: CNY 20 off applies if app (c) is true and "Double points" is not triggered, but this is overridden by e being true.

## Execution Checklist
1. **Check if e (store-brand item) is true**: 
   - Yes (order includes store-brand item). 
   - Apply "Double points".
2. **If e is false**: 
   - Check if b (member) and d (subtotal ≥ 200) are true. 
   - b is false (Regular customer), so this condition fails.
3. **If both e and b+d are false**: 
   - Check if a (first order) and c (app) are true. 
   - a is true (prior_completed_orders = 0), c is true (order_channel = App). 
   - Apply "Double points".

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c).
- Ensure all six facts (a, b, c, d, e, f) are uniquely assigned across conditions.
- "Double points" takes precedence over other promotions when applicable.
- Free shipping (OD-od08-h19) only applies if d and e are both true, which is not the case here.
- CNY 20 off (OD-od08-h05) is only applied if "Double points" is not triggered and c is true, but e being true overrides this.

Current observations and environment feedback always override this skill.