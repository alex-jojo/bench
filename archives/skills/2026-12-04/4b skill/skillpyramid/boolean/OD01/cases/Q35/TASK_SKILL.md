# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order conditions, prioritizing the first true condition in a predefined sequence.

## Possible Strategies
1. Check conditions in order: a (first order), then (b AND c) (membership and app usage), then (d AND e) (subtotal ≥ 200 and store-brand item). 
2. If none of these are true, apply the default promotion.

## Retrieved Lessons
- **OD-od01-h05**: Applies "CNY 20 off" when subtotal meets threshold (d).
- **OD-od01-h19**: Applies "Double points" for member (b) + store-brand item (e).
- **OD-od01-h18**: Applies "Free shipping" for specific criteria (d AND e).
- **evaluate-promotion-conditions**: Sequential evaluation of conditions (a → b/c → d/e → f).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - **False** (prior completed orders = 2).

2. **Check condition b AND c**: Is the customer a member (b) and placed via app (c)?  
   - **False** (membership = "Regular customer", order channel = "Website").

3. **Check condition d AND e**: Is the subtotal ≥ 200 (d) and includes store-brand item (e)?  
   - **False** (subtotal = 86, product brands = "Third-party brands only").

4. **Apply default**: If all conditions are false, use "No promotion".

## Cautions
- Conditions must be evaluated in strict order (a → b/c → d/e → f).
- Ensure environment feedback overrides any assumptions.
- The default is "No promotion" when none of the conditions are met.