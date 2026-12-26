# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on predefined conditions evaluated in sequence. If none of the conditions are met, the default "No promotion" is applied.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check each condition sequentially. The first true condition determines the promotion.
2. **Use Retrieved Lessons**: Leverage examples from similar cases to infer condition structures (e.g., membership + subtotal, store-brand + weekend).
3. **Default to "No Promotion"**: If all conditions are false, apply the default label.

## Retrieved Lessons
- **OD-od10-h03**: Membership (b) and subtotal ≥ 200 (d) → "CNY 20 off".
- **OD-od10-h16**: Subtotal ≥ 200 (d), store-brand (e), and weekend (f) → "CNY 20 off".
- **OD-od10-h01**: Default "No promotion" when none of the three conditions are met.

## Execution Checklist
1. **Check Condition 1**: Is the order a first order (a) and placed via app (c)?  
   - If **true**, apply **"Double points"**.  
   - If **false**, proceed to Condition 2.  

2. **Check Condition 2**: Is the customer a member (b) and the subtotal ≥ CNY 200 (d)?  
   - If **true**, apply **"CNY 20 off"**.  
   - If **false**, proceed to Condition 3.  

3. **Check Condition 3**: Does the order include a store-brand item (e) and occur on Saturday (f)?  
   - If **true**, apply **"Free shipping"**.  
   - If **false**, apply **"No promotion"**.  

## Cautions
- **Order Evaluation Order**: Conditions must be checked in the specified sequence. Earlier conditions override later ones if met.
- **Fact Mapping**: Ensure each of the six facts (a, b, c, d, e, f) is correctly mapped to the conditions.
- **Environment Feedback**: Current observations and feedback always override the skill’s logic.

Current observations and environment feedback always override this skill.