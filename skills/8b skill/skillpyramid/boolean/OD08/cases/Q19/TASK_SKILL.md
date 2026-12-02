# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the first true condition from three ordered rules or default to "No promotion" if all conditions fail.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check the three conditions sequentially using the order's facts (a-f).
2. **Map Conditions to Promotions**: Use the retrieved lessons to associate condition combinations with promotion labels.
3. **Default to No Promotion**: If all conditions are false, apply the default label.

## Retrieved Lessons
- **OD-od08-h09**: If the customer's first order (a) is true, the promotion is "Double points".
- **OD-od08-h17**: If the customer is a member (b) and placed the order via the app (c), the promotion is "CNY 20 off".
- **OD-od08-h20**: If the customer's first order (a) and membership (b) are both true, "Double points" applies.
- **OD-od08-h15**: If the customer has no prior orders (a) and orders on Saturday (f), the promotion defaults to "No promotion" if other conditions fail.

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a) true?  
   - If **yes**, apply "Double points" (based on OD-od08-h09 and OD-od08-h20).  
   - If **no**, proceed to Condition 2.  

2. **Check Condition 2**: Are the customer a member (b) and placed via app (c) true?  
   - If **yes**, apply "CNY 20 off" (based on OD-od08-h17).  
   - If **no**, proceed to Condition 3.  

3. **Check Condition 3**: Is the order subtotal ≥ CNY 200 (d) or includes a store-brand item (e) or placed on Saturday/Sunday (f)?  
   - If **yes**, apply "Free shipping" (based on inferred logic from retrieved skills).  
   - If **no**, apply the default "No promotion".  

## Cautions
- **Condition Order Matters**: Ensure conditions are evaluated in the exact sequence provided.  
- **Avoid Overlapping Facts**: Each of the six facts (a-f) must be used exactly once across the three conditions.  
- **Default Rule**: If all conditions are false, "No promotion" is the fallback.  
- **Feedback Dependency**: Historical feedback may override assumptions; prioritize current observations.  

Current observations and environment feedback always override this skill.