# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in the evaluation sequence (a → b → c → d → e → f) or default to "No promotion".

## Possible Strategies
1. Check if the order is the customer's first (a). If true, apply "CNY 20 off".
2. If a is false, check if the order was placed via app (c). If true, apply "CNY 20 off".
3. If c is false, check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
4. If all three conditions are false, apply default "No promotion".

## Retrieved Lessons
- **OD-od07-h17**: Apply "CNY 20 off" if the first true condition is `a` (first order).
- **CNY-20-off-promotion**: Apply "CNY 20 off" if condition `d` (subtotal ≥200) is the first true condition.
- **OD-od07-h04**: Apply "CNY 20 off" if condition `e` (store-brand item) is the first true condition.
- **Condition-Evaluation-Order**: Conditions are evaluated in strict sequence (a → b → c → d → e → f).

## Execution Checklist
- **Check condition a**: Is this the customer's first order?  
  - Yes → Apply "CNY 20 off" (OD-od07-h17).  
  - No → Proceed to check condition b.  
- **Check condition b**: Is the customer a member?  
  - Yes → Apply promotion tied to membership (if applicable).  
  - No → Proceed to check condition c.  
- **Check condition c**: Was the order placed via app?  
  - Yes → Apply "CNY 20 off" (OD-od07-h09).  
  - No → Proceed to check condition d.  
- **Check condition d**: Is the subtotal ≥ CNY 200?  
  - Yes → Apply "CNY 20 off" (CNY-20-off-promotion).  
  - No → Proceed to check condition e.  
- **Check condition e**: Does the order include a store-brand item?  
  - Yes → Apply "CNY 20 off" (OD-od07-h04).  
  - No → Proceed to check condition f.  
- **Check condition f**: Was the order placed on weekend?  
  - Yes → Apply promotion tied to weekend (if applicable).  
  - No → Apply default "No promotion".

## Cautions
- Prioritize condition a over all others. If a is true, no further conditions are checked.
- Ensure accurate tracking of condition truth values (e.g., "Regular customer" makes b false).
- "CNY 20 off" applies to multiple conditions (a, c, d, e) but only if they are the first true condition.
- Default to "No promotion" only if all conditions (a, b, c, d, e, f) are false.

Current observations and environment feedback always override this skill.