# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition evaluated in the ordered sequence of facts.

## Possible Strategies
Evaluate the six facts (a-f) in the specified order (a → b → c → d → e → f) and apply the corresponding promotion for the first true condition. If none are true, default to "No promotion".

## Retrieved Lessons
- **OD-od07-h17**: Apply "CNY 20 off" if the first true condition is `a` (first order).
- **OD-od07-h04**: Apply "CNY 20 off" if the first true condition is `e` (store-brand item).
- **CNY-20-off-promotion**: Apply "CNY 20 off" if the first true condition is `d` (subtotal ≥200).
- **OD-od07-h09**: Apply "CNY 20 off" if the first true condition is `b` (membership) or `c` (app).
- **OD-od07-h11**: Apply "Double points" if the first true condition is `b` (membership) and `f` (weekend).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - Yes → Apply "CNY 20 off" (OD-od07-h17).  
   - No → Proceed to condition b.

2. **Check condition b**: Is the customer a member?  
   - Yes → Apply "CNY 20 off" (OD-od07-h09).  
   - No → Proceed to condition c.

3. **Check condition c**: Was the order placed through the app?  
   - Yes → Apply "CNY 20 off" (OD-od07-h09).  
   - No → Proceed to condition d.

4. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - Yes → Apply "CNY 20 off" (CNY-20-off-promotion).  
   - No → Proceed to condition e.

5. **Check condition e**: Does the order include a store-brand item?  
   - Yes → Apply "CNY 20 off" (OD-od07-h04).  
   - No → Proceed to condition f.

6. **Check condition f**: Was the order placed on a weekend?  
   - Yes → Apply "Double points" (OD-od07-h11).  
   - No → Apply default "No promotion".

## Cautions
- Ensure conditions are evaluated in the strict order: a → b → c → d → e → f.  
- Verify that each fact is used exactly once across conditions.  
- Default to "No promotion" only if all conditions are false.  
- Avoid overriding condition evaluation logic from shared skills.  
- Confirm that "Double points" is only applied if both `b` and `f` are true.