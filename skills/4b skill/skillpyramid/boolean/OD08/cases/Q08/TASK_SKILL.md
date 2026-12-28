# promotion-assignment-based-on-order-conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes, evaluating three conditions in sequence and applying the first true condition's promotion, or defaulting to "No promotion" if none apply.

## Possible Strategies
Evaluate the three conditions in order: (1) first order (a), (2) subtotal ≥ CNY 200 (d), (3) weekend order (f). Each condition maps to a specific promotion, with the default being "No promotion".

## Retrieved Lessons
- **Sequential-Condition-Evaluation-for-Promotions**: Ensures conditions are checked in strict order, using all six facts (a, b, c, d, e, f) exactly once.
- **OD-od08-h07**: Applies "Free shipping" if the order is placed on Saturday/Sunday (f).
- **OD-od08-h14**: Applies "Free shipping" if the subtotal meets the threshold (d).

## Execution Checklist
1. **Check Condition a (First Order)**: 
   - The customer has zero prior completed orders (a = true). 
   - **Promotion**: "Double points" (based on condition a being true).
2. **Check Condition d (Subtotal ≥ CNY 200)**: 
   - The subtotal is 218 CNY (d = true), but the order was placed via app (c = true), so this condition does not override a.
3. **Check Condition f (Weekend Order)**: 
   - The order was placed on Wednesday (f = false). 
   - **Promotion**: Not applicable.
4. **Default**: "No promotion" if none of the conditions are true. 

## Cautions
- Conditions must be evaluated in strict order (a → d → f). 
- Environment feedback overrides the logic. 
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions. 
- "Free shipping" may only apply if condition d is true and the order is not placed via app (c = false). 

Current observations and environment feedback always override this skill.