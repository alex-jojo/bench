# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's attributes and condition evaluation.

## Possible Strategies
Evaluate the conditions in order of a (first order), d (subtotal ≥200), and f (Saturday). The first true condition determines the promotion; otherwise, use the default.

## Retrieved Lessons
- **OD-od05-h05**: Free shipping applies if the order meets d (subtotal ≥200) and f (Saturday).
- **OD-od05-h04**: Free shipping applies if the order is placed on Saturday (f), overriding other conditions.
- **OD-od05-h14**: CNY 20 off applies if the order meets d (subtotal ≥200) and e (store-brand item).

## Execution Checklist
1. **Check if a is true**:  
   - a = This is the customer's first order (prior_completed_orders = 0).  
   - **Current case**: prior_completed_orders = 2 → a is false.  
   - **Action**: Skip this condition.

2. **Check if d is true**:  
   - d = Merchandise subtotal ≥ CNY 200.  
   - **Current case**: subtotal = 86 → d is false.  
   - **Action**: Skip this condition.

3. **Check if f is true**:  
   - f = Order placed on Saturday or Sunday.  
   - **Current case**: order_day = "Saturday" → f is true.  
   - **Action**: Apply "Free shipping".

4. **Default**:  
   - If all conditions are false, apply "No promotion".  
   - **Current case**: f is true → skip this step.

## Cautions
- Conditions must be evaluated in strict order (a → d → f).  
- Ensure each fact is used exactly once across conditions.  
- Environment feedback always overrides the skill's recommendations.  
- Verify that the order's attributes (e.g., store-brand item) do not interfere with condition prioritization.  

Current observations and environment feedback always override this skill.