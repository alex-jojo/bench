# Promotion Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label by evaluating conditions in a specified order, applying the first true condition's associated promotion, and defaulting to "No promotion" if none apply.

## Possible Strategies
1. **Evaluate Conditions Sequentially**: Check each condition in the specified order to find the first true one.
2. **Map Conditions to Promotions**: Use known mappings (e.g., subtotal ≥ CNY 200 → "CNY 20 off", store-brand or weekend → "Free shipping") to determine the promotion.
3. **Default Fallback**: If all conditions are false, select "No promotion".

## Retrieved Lessons
- **OD-od07-h20**: A subtotal ≥ CNY 200 (d) strongly correlates with "CNY 20 off". The incorrect submission of "Double points" confirms this mapping.
- **OD-od07-h14**: Store-brand (e) or weekend (f) conditions map to "Free shipping".
- **promotion-selection-logic**: Conditions must be evaluated in sequence, with the first true condition determining the promotion.

## Execution Checklist
- **Check Condition 1**: Is the order a first order (a)?  
  - If **true**, apply "Double points" (if mapped).  
  - If **false**, proceed to Condition 2.  
- **Check Condition 2**: Is the customer a member (b) or placed via app (c)?  
  - If **true**, apply "CNY 20 off" (if mapped).  
  - If **false**, proceed to Condition 3.  
- **Check Condition 3**: Is the subtotal ≥ CNY 200 (d), includes store-brand (e), or placed on weekend (f)?  
  - If **true**, apply "Free shipping" (if mapped).  
  - If **false**, default to "No promotion".  

## Cautions
- **Condition Order Matters**: Conditions must be evaluated strictly in the specified sequence.  
- **Mapping Uncertainty**: Promotions for conditions like "Double points" are unresolved without explicit definitions.  
- **Default Rule**: "No promotion" applies only if all conditions are false.  

Current observations and environment feedback always override this skill.